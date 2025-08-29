from django.utils.timezone import now
from rest_framework import status
from rest_framework.generics import ListAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from team.models import TeamMember
from visitors_details.models import Visitor
from .serializers import TeamMemberSerializer
from ipware import get_client_ip

class TeamList(ListAPIView):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer




