from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import RecommendRequestSerializer
from .loader import get_bundle
from django.http import JsonResponse


class RecommendView(APIView):
    def post(self, request):
        s = RecommendRequestSerializer(data=request.data)
        s.is_valid(raise_exception=True)

        user_id = s.validated_data["user_id"]
        n = s.validated_data["n"]

        bundle = get_bundle()
        model = bundle["model"]
        user_to_index = bundle["user_to_index"]
        user_item = bundle["user_item_matrix"]
        index_to_item = bundle["index_to_item"]

        u = user_to_index[user_id]

        item_indices, scores = model.recommend(
            userid=u,
            user_items=user_item[u],
            N=n,
            filter_already_liked_items=True
        )

        rec_item_ids = [index_to_item[i] for i in item_indices]

        return Response(
            {"user_id": user_id, "recommendations": rec_item_ids, "fallback": False},
            status=status.HTTP_200_OK
        )
