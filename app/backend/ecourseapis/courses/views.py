from django.http import HttpResponse
from rest_framework import viewsets, generics, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from courses.models import Category, Course
from courses import serializers, paginators

# Create your views here.
def index(request):
    return HttpResponse('Hellow World!')

class CategoryViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Category.objects.filter(active=True)
    serializer_class = serializers.CategorySerializer

class CourseViewSet(viewsets.ViewSet, generics.ListAPIView):
    queryset = Course.objects.filter(active=True)
    serializer_class = serializers.CourseSerializer
    pagination_class = paginators.CoursePaginator
    filter_backends = [filters.SearchFilter]
    search_fields = ['subject', '=category__id']

    def get_queryset(self):
        query = self.queryset

        q = self.request.query_params.get('q')
        if q:
            query = query.filter(subject__icontains=q)

        return query

    @action(methods=['GET'], url_path='lessons', detail=True)
    def get_lessons(self, request, pk):
        lessons = self.get_object().lesson_set.filter(active=True)

        return Response(serializers.LessonSerializer(lessons, many=True).data)