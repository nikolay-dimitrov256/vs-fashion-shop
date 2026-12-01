from rest_framework.authentication import SessionAuthentication, TokenAuthentication
from rest_framework.generics import ListCreateAPIView
from rest_framework.permissions import IsAuthenticated

from fashionShop.api.serializers import DraftItemAISerializer
from fashionShop.items.models import DraftItem


class DraftItemListCreateView(ListCreateAPIView):
    serializer_class = DraftItemAISerializer
    queryset = DraftItem.objects.all().order_by('pk')
    authentication_classes = [SessionAuthentication, TokenAuthentication]
    permission_classes = [IsAuthenticated]