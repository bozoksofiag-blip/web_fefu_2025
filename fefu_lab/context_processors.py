def user_profile(request):
    if request.user.is_authenticated:
        try:
            return {
                'user_profile': request.user.student_profile
            }
        except Student.DoesNotExist:
            return {'user_profile': None}
    return {}