from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from .models import ClientMaster, InvestmentAvenueMaster, ClientDetailMaster


class ClientMasterViewSet(viewsets.ViewSet):
    """ViewSet for managing clients"""
    permission_classes = [IsAuthenticated]

    def list(self, request):
        """Get all clients"""
        clients = ClientMaster.objects.filter(is_active=True).order_by('client_name')
        
        data = []
        for client in clients:
            data.append({
                'client_code': client.client_code,
                'group_name': client.group_name,
                'client_name': client.client_name,
                'pan': client.pan,
                'mobile': client.mobile,
                'email': client.email,
                'dob': client.dob.isoformat() if client.dob else None,
                'address': client.address,
                'is_active': client.is_active,
                'created_at': client.created_at.isoformat(),
                'updated_at': client.updated_at.isoformat(),
            })
        
        return Response(data)

    def retrieve(self, request, pk=None):
        """Get a specific client"""
        client = get_object_or_404(ClientMaster, client_code=pk)
        
        return Response({
            'client_code': client.client_code,
            'group_name': client.group_name,
            'client_name': client.client_name,
            'pan': client.pan,
            'mobile': client.mobile,
            'email': client.email,
            'dob': client.dob.isoformat() if client.dob else None,
            'address': client.address,
            'is_active': client.is_active,
            'created_at': client.created_at.isoformat(),
            'updated_at': client.updated_at.isoformat(),
        })

    def create(self, request):
        """Create a new client"""
        data = request.data
        
        try:
            client = ClientMaster.objects.create(
                client_code=data['client_code'],
                group_name=data['group_name'],
                client_name=data['client_name'],
                pan=data['pan'],
                aadhaar=data['aadhaar'],
                mobile=data['mobile'],
                email=data['email'],
                dob=data['dob'],
                address=data['address'],
                is_active=data.get('is_active', True),
            )
            
            return Response({
                'client_code': client.client_code,
                'group_name': client.group_name,
                'client_name': client.client_name,
                'pan': client.pan,
                'mobile': client.mobile,
                'email': client.email,
                'dob': client.dob.isoformat() if client.dob else None,
                'address': client.address,
                'is_active': client.is_active,
                'created_at': client.created_at.isoformat(),
                'updated_at': client.updated_at.isoformat(),
            }, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )

    def update(self, request, pk=None):
        """Update a client"""
        client = get_object_or_404(ClientMaster, client_code=pk)
        data = request.data
        
        try:
            client.group_name = data.get('group_name', client.group_name)
            client.client_name = data.get('client_name', client.client_name)
            client.pan = data.get('pan', client.pan)
            client.mobile = data.get('mobile', client.mobile)
            client.email = data.get('email', client.email)
            client.dob = data.get('dob', client.dob)
            client.address = data.get('address', client.address)
            client.is_active = data.get('is_active', client.is_active)
            client.save()
            
            return Response({
                'client_code': client.client_code,
                'group_name': client.group_name,
                'client_name': client.client_name,
                'pan': client.pan,
                'mobile': client.mobile,
                'email': client.email,
                'dob': client.dob.isoformat() if client.dob else None,
                'address': client.address,
                'is_active': client.is_active,
                'created_at': client.created_at.isoformat(),
                'updated_at': client.updated_at.isoformat(),
            })
            
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )

    def destroy(self, request, pk=None):
        """Delete a client (soft delete by setting is_active=False)"""
        client = get_object_or_404(ClientMaster, client_code=pk)
        
        try:
            client.is_active = False
            client.save()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )


class InvestmentAvenueMasterViewSet(viewsets.ViewSet):
    """ViewSet for managing investment avenues"""
    permission_classes = [IsAuthenticated]

    def list(self, request):
        """Get all investment avenues"""
        avenues = InvestmentAvenueMaster.objects.filter(is_active=True).order_by('avenue_name')
        
        data = []
        for avenue in avenues:
            data.append({
                'avenue_id': avenue.avenue_id,
                'avenue_name': avenue.avenue_name,
                'investment_type': avenue.investment_type,
                'description': avenue.description,
                'is_active': avenue.is_active,
                'created_at': avenue.created_at.isoformat(),
                'updated_at': avenue.updated_at.isoformat(),
            })
        
        return Response(data)

    def retrieve(self, request, pk=None):
        """Get a specific investment avenue"""
        avenue = get_object_or_404(InvestmentAvenueMaster, avenue_id=pk)
        
        return Response({
            'avenue_id': avenue.avenue_id,
            'avenue_name': avenue.avenue_name,
            'investment_type': avenue.investment_type,
            'description': avenue.description,
            'is_active': avenue.is_active,
            'created_at': avenue.created_at.isoformat(),
            'updated_at': avenue.updated_at.isoformat(),
        })

    def create(self, request):
        """Create a new investment avenue"""
        data = request.data
        
        try:
            avenue = InvestmentAvenueMaster.objects.create(
                avenue_name=data['avenue_name'],
                investment_type=data['investment_type'],
                description=data.get('description', ''),
                is_active=data.get('is_active', True),
            )
            
            return Response({
                'avenue_id': avenue.avenue_id,
                'avenue_name': avenue.avenue_name,
                'investment_type': avenue.investment_type,
                'description': avenue.description,
                'is_active': avenue.is_active,
                'created_at': avenue.created_at.isoformat(),
                'updated_at': avenue.updated_at.isoformat(),
            }, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )

    def update(self, request, pk=None):
        """Update an investment avenue"""
        avenue = get_object_or_404(InvestmentAvenueMaster, avenue_id=pk)
        data = request.data
        
        try:
            avenue.avenue_name = data.get('avenue_name', avenue.avenue_name)
            avenue.investment_type = data.get('investment_type', avenue.investment_type)
            avenue.description = data.get('description', avenue.description)
            avenue.is_active = data.get('is_active', avenue.is_active)
            avenue.save()
            
            return Response({
                'avenue_id': avenue.avenue_id,
                'avenue_name': avenue.avenue_name,
                'investment_type': avenue.investment_type,
                'description': avenue.description,
                'is_active': avenue.is_active,
                'created_at': avenue.created_at.isoformat(),
                'updated_at': avenue.updated_at.isoformat(),
            })
            
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )

    def destroy(self, request, pk=None):
        """Delete an investment avenue (soft delete)"""
        avenue = get_object_or_404(InvestmentAvenueMaster, avenue_id=pk)
        
        try:
            avenue.is_active = False
            avenue.save()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Exception as e:
            return Response(
                {'error': str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )
