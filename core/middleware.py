from django.contrib.auth import get_user
from django.contrib.auth.models import AnonymousUser
from .appwrite_service import AppwriteService
import logging

logger = logging.getLogger(__name__)


class AppwriteAuthenticationMiddleware:
    """Middleware to authenticate users using Appwrite JWT tokens"""
    
    def __init__(self, get_response):
        self.get_response = get_response
        self.appwrite_service = AppwriteService()
    
    def __call__(self, request):
        # Check for Authorization header
        auth_header = request.META.get('HTTP_AUTHORIZATION', '')
        
        if auth_header.startswith('Bearer '):
            token = auth_header.split(' ')[1]
            
            # Verify token with Appwrite
            result = self.appwrite_service.verify_token(token)
            
            if result['success']:
                user_data = result['user']
                # Get or create Django user
                from django.contrib.auth.models import User
                
                user, created = User.objects.get_or_create(
                    username=user_data['id'],
                    defaults={
                        'email': user_data['email'],
                        'first_name': user_data.get('name', '').split(' ')[0] if user_data.get('name') else '',
                        'last_name': ' '.join(user_data.get('name', '').split(' ')[1:]) if user_data.get('name') and len(user_data.get('name', '').split(' ')) > 1 else '',
                    }
                )
                
                if not created:
                    # Update existing user data
                    user.email = user_data['email']
                    if user_data.get('name'):
                        name_parts = user_data['name'].split(' ')
                        user.first_name = name_parts[0]
                        user.last_name = ' '.join(name_parts[1:]) if len(name_parts) > 1 else ''
                    user.save()
                
                request.user = user
                logger.info(f"Authenticated user: {user.username}")
            else:
                request.user = AnonymousUser()
                logger.warning(f"Authentication failed: {result.get('error', 'Unknown error')}")
        else:
            request.user = AnonymousUser()
        
        response = self.get_response(request)
        return response
