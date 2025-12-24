from rest_framework .permissions import BasePermission

class BookingAndReview(BasePermission):
    def has_permission(self, request, view):
        if request.user.user_role == 'guest':
            return True
        elif request.user.user_role == 'host':
            return False