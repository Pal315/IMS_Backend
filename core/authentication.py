from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.models import User
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed
from .appwrite_service import AppwriteService
import logging

logger = logging.getLogger(__name__)


class AppwriteAuthenticationBackend(BaseBackend):
    """Custom authentication backend for Appwrite"""
    
    def authenticate(self, request, token=None, **kwargs):
        """Authenticate user using Appwrite token"""
        if not token:
            return None
        
        appwrite_service = AppwriteService()
        result = appwrite_service.verify_token(token)
        
        if result['success']:
            user_data = result['user']
            # Get or create Django user
            user, created = User.objects.get_or_create(
                username=user_data['id'],
                defaults={
                    'email': user_data['email'],
                    'first_name': user_data.get('name', '').split(' ')[0] if user_data.get('name') else '',
                    'last_name': ' '.join(user_data.get('name', '').split(' ')[1:]) if user_data.get('name') and len(user_data.get('name', '').split(' ')) > 1 else '',
                }
            )
            
            if created:
                logger.info(f"Created new Django user for Appwrite user: {user_data['id']}")
            else:
                # Update existing user data
                user.email = user_data['email']
                if user_data.get('name'):
                    name_parts = user_data['name'].split(' ')
                    user.first_name = name_parts[0]
                    user.last_name = ' '.join(name_parts[1:]) if len(name_parts) > 1 else ''
                user.save()
                logger.info(f"Updated Django user for Appwrite user: {user_data['id']}")
            
            return user
        
        logger.warning(f"Authentication failed: {result.get('error', 'Unknown error')}")
        return None
    
    def get_user(self, user_id):
        """Get user by ID"""
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None


class AppwriteJWTAuthentication(BaseAuthentication):
    """REST Framework authentication class for Appwrite JWT tokens"""
    
    def authenticate(self, request):
        """Authenticate using Appwrite JWT from Authorization header"""
        auth_header = request.META.get('HTTP_AUTHORIZATION', '')
        
        if not auth_header.startswith('Bearer '):
            return None
        
        token = auth_header.split(' ')[1]
        
        appwrite_service = AppwriteService()
        result = appwrite_service.verify_token(token)
        
        if result['success']:
            user_data = result['user']
            # Get or create Django user
            user, created = User.objects.get_or_create(
                username=user_data['id'],
                defaults={
                    'email': user_data['email'],
                    'first_name': user_data.get('name', '').split(' ')[0] if user_data.get('name') else '',
                    'last_name': ' '.join(user_data.get('name', '').split(' ')[1:]) if user_data.get('name') and len(user_data.get('name', '').split(' ')) > 1 else '',
                }
            )
            
            if created:
                logger.info(f"Created new Django user for Appwrite user: {user_data['id']}")
            else:
                # Update existing user data
                user.email = user_data['email']
                if user_data.get('name'):
                    name_parts = user_data['name'].split(' ')
                    user.first_name = name_parts[0]
                    user.last_name = ' '.join(name_parts[1:]) if len(name_parts) > 1 else ''
                user.save()
                logger.info(f"Updated Django user for Appwrite user: {user_data['id']}")
            
            return (user, None)
        
        logger.warning(f"Authentication failed: {result.get('error', 'Unknown error')}")
        raise AuthenticationFailed(result.get('error', 'Invalid token'))
