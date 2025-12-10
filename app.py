import os
import time
from flask import Flask, send_from_directory
from flask_restful import Resource, Api, reqparse
from pymongo import MongoClient, DESCENDING
from pymongo.errors import ConnectionFailure, PyMongoError

app = Flask(__name__, static_folder='static', static_url_path='/static')
api = Api(app)

DB_HOST = os.environ.get('DB_PORT_27017_TCP_ADDR', 'localhost')
MONGO_URI = f'mongodb://{DB_HOST}:27017'
client = None
db = None

def init_db():
    global client, db
    try:
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
        client.server_info()
        db = client['snake_db']

        db.scores.create_index([('score', DESCENDING)])
        db.scores.create_index([('timestamp', DESCENDING)])

        print(f"Connected to MongoDB at {MONGO_URI}")
        return True
    except ConnectionFailure as e:
        print(f"Could not connect to MongoDB: {e}")
        return False
    
init_db()

score_parser = reqparse.RequestParser()
score_parser.add_argument('user', type=str, default='anon', location='json',
                         help='Username (optional, defaults to "anon")')
score_parser.add_argument('score', type=int, required=True, location='json',
                         help='Score is required and must be an integer')

score_update_parser = reqparse.RequestParser()
score_update_parser.add_argument('user', type=str, location='json')
score_update_parser.add_argument('score', type=int, location='json')

class ScoreList(Resource):
    
    def get(self):
        """READ: Get top 10 scores (leaderboard)"""
        if db is None:
            return {'error': 'database unavailable'}, 503
        
        try:
            limit = 10
            
            items = list(db.scores.find(
                {},
                {'_id': 1, 'user': 1, 'score': 1, 'timestamp': 1}
            ).sort('score', DESCENDING).limit(limit))
            
            # Convert ObjectId to string
            for item in items:
                item['id'] = str(item.pop('_id'))
            
            return {
                'count': len(items),
                'scores': items
            }, 200
            
        except PyMongoError as e:
            print(f"Database error: {e}")
            return {'error': 'database error'}, 500
    
    def post(self):

        if db is None:
            return {'error': 'database unavailable'}, 503
        
        try:
            args = score_parser.parse_args()
            
            # Validate score
            score = args['score']
            if score < 0:
                return {'error': 'score cannot be negative'}, 400
            if score > 100000:
                return {'error': 'score too high (max: 100000)'}, 400
            
            # Validate username
            user = args['user'].strip()
            if not user:
                user = 'anon'
            if len(user) > 50:
                return {'error': 'username too long (max: 50 chars)'}, 400
            
            # Create score document
            doc = {
                'user': user,
                'score': score,
                'timestamp': int(time.time() * 1000)
            }
            
            # Insert into database
            result = db.scores.insert_one(doc)
            
            return {
                'message': 'score created successfully',
                'id': str(result.inserted_id),
                'user': user,
                'score': score,
                'timestamp': doc['timestamp']
            }, 201
            
        except PyMongoError as e:
            print(f"Database error: {e}")
            return {'error': 'database error'}, 500


class Score(Resource):
    
    def get(self, score_id):
        """READ: Get a specific score by ID"""
        if db is None:
            return {'error': 'database unavailable'}, 503
        
        try:
            from bson.objectid import ObjectId
            
            try:
                obj_id = ObjectId(score_id)
            except:
                return {'error': 'invalid score ID format'}, 400
            
            score = db.scores.find_one({'_id': obj_id})
            
            if not score:
                return {'error': 'score not found'}, 404
            
            score['id'] = str(score.pop('_id'))
            return score, 200
            
        except PyMongoError as e:
            print(f"Database error: {e}")
            return {'error': 'database error'}, 500
    
    def put(self, score_id):
        """UPDATE: Update a specific score"""
        if db is None:
            return {'error': 'database unavailable'}, 503
        
        try:
            from bson.objectid import ObjectId
            
            try:
                obj_id = ObjectId(score_id)
            except:
                return {'error': 'invalid score ID format'}, 400
            
            args = score_update_parser.parse_args()
            
            # Build update document
            update_fields = {}
            if args['user'] is not None:
                user = args['user'].strip()
                if len(user) > 50:
                    return {'error': 'username too long (max: 50 chars)'}, 400
                update_fields['user'] = user
            
            if args['score'] is not None:
                score = args['score']
                if score < 0:
                    return {'error': 'score cannot be negative'}, 400
                if score > 100000:
                    return {'error': 'score too high (max: 100000)'}, 400
                update_fields['score'] = score
            
            if not update_fields:
                return {'error': 'no fields to update'}, 400
            
            result = db.scores.update_one(
                {'_id': obj_id},
                {'$set': update_fields}
            )
            
            if result.matched_count == 0:
                return {'error': 'score not found'}, 404
            
            return {
                'message': 'score updated successfully',
                'id': score_id,
                'updated_fields': update_fields
            }, 200
            
        except PyMongoError as e:
            print(f"Database error: {e}")
            return {'error': 'database error'}, 500
    
    def delete(self, score_id):
        """DELETE: Delete a specific score"""
        if db is None:
            return {'error': 'database unavailable'}, 503
        
        try:
            from bson.objectid import ObjectId
            
            try:
                obj_id = ObjectId(score_id)
            except:
                return {'error': 'invalid score ID format'}, 400
            
            result = db.scores.delete_one({'_id': obj_id})
            
            if result.deleted_count == 0:
                return {'error': 'score not found'}, 404
            
            return {
                'message': 'score deleted successfully',
                'id': score_id
            }, 200
            
        except PyMongoError as e:
            print(f"Database error: {e}")
            return {'error': 'database error'}, 500


# Serve static files
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


# Register REST API endpoints
api.add_resource(ScoreList, '/api/scores')
api.add_resource(Score, '/api/scores/<string:score_id>')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)