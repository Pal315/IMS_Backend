from appwrite.client import Client
from appwrite.services.account import Account
from appwrite.services.users import Users
from appwrite.exception import AppwriteException
from django.conf import settings
import logging

logger = logging.getLogger(__name__)


class AppwriteService:
    """Service class for Appwrite authentication and user management"""
    
    def __init__(self):
        self.client = Client()
        self.client.set_endpoint(settings.APPWRITE_ENDPOINT)
        self.client.set_project(settings.APPWRITE_PROJECT_ID)
        self.client.set_key(settings.APPWRITE_API_KEY)
        
        self.users = Users(self.client)
    
    def verify_token(self, token):
        """Verify JWT token with Appwrite"""
        try:
            # Create a new client instance for JWT verification (without API key)
            jwt_client = Client()
            jwt_client.set_endpoint(settings.APPWRITE_ENDPOINT)
            jwt_client.set_project(settings.APPWRITE_PROJECT_ID)
            jwt_client.set_jwt(token)
            
            account = Account(jwt_client)
            user = account.get()
            return {
                'success': True,
                'user': {
                    'id': user['$id'],
                    'email': user['email'],
                    'name': user.get('name', ''),
                    'prefs': user.get('prefs', {})
                }
            }
        except AppwriteException as e:
            logger.error(f"Appwrite authentication error: {e.message}")
            return {
                'success': False,
                'error': e.message
            }
        except Exception as e:
            logger.error(f"Unexpected error during authentication: {str(e)}")
            return {
                'success': False,
                'error': 'Authentication failed'
            }
    
    def get_user_by_id(self, user_id):
        """Get user details by ID"""
        try:
            user = self.users.get(user_id)
            return {
                'success': True,
                'user': {
                    'id': user['$id'],
                    'email': user['email'],
                    'name': user.get('name', ''),
                    'prefs': user.get('prefs', {})
                }
            }
        except AppwriteException as e:
            logger.error(f"Error fetching user: {e.message}")
            return {
                'success': False,
                'error': e.message
            }
    
    def create_user(self, user_id, email, password, name=None):
        """Create a new user in Appwrite"""
        try:
            user = self.users.create(
                user_id=user_id,
                email=email,
                password=password,
                name=name
            )
            return {
                'success': True,
                'user': {
                    'id': user['$id'],
                    'email': user['email'],
                    'name': user.get('name', '')
                }
            }
        except AppwriteException as e:
            logger.error(f"Error creating user: {e.message}")
            return {
                'success': False,
                'error': e.message
            }
    
    def update_user(self, user_id, **kwargs):
        """Update user details"""
        try:
            user = self.users.update(
                user_id=user_id,
                **kwargs
            )
            return {
                'success': True,
                'user': {
                    'id': user['$id'],
                    'email': user['email'],
                    'name': user.get('name', '')
                }
            }
        except AppwriteException as e:
            logger.error(f"Error updating user: {e.message}")
            return {
                'success': False,
                'error': e.message
            }
    
    def delete_user(self, user_id):
        """Delete user from Appwrite"""
        try:
            self.users.delete(user_id)
            return {
                'success': True,
                'message': 'User deleted successfully'
            }
        except AppwriteException as e:
            logger.error(f"Error deleting user: {e.message}")
            return {
                'success': False,
                'error': e.message
            }
