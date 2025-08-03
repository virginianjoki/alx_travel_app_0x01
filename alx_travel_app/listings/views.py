from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, filters
from .models import Listing, Booking
from .serializers import ListingSerializer, BookingSerializer


class ListingViewSet(viewsets.ModelViewSet):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "location", "description"]
    ordering_fields = ["price_per_night"]


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.select_related("listing").all()
    serializer_class = BookingSerializer
    filter_backends = [filters.OrderingFilter]
    ordering_fields = ["check_in", "check_out"]
