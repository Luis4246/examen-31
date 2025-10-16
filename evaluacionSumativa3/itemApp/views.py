from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Reserva
from .serializers import ReservaSerializer
from django.shortcuts import get_object_or_404


class ReservaListCreate(APIView):
    def get(self, request):
        qs = Reserva.objects.all().order_by("-fecha","-hora")
        return Response(ReservaSerializer(qs, many=True).data)

    def post(self, request):
        ser = ReservaSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

class ReservaDetail(APIView):
    def get_object(self, pk):
        return get_object_or_404(Reserva, pk=pk)

    def get(self, request, pk):
        return Response(ReservaSerializer(self.get_object(pk)).data)

    def put(self, request, pk):
        obj = self.get_object(pk)
        ser = ReservaSerializer(obj, data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        self.get_object(pk).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
