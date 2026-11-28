from django.contrib import admin
from .models import Quiz, QuizQuestion, QuizAttempt, UserProfile, Profile, Like


class QuizQuestionInline(admin.StackedInline):
    model = QuizQuestion
    extra = 1
    fields = (
        "order", "text",
        ("option_a", "option_b"),
        ("option_c", "option_d"),
        "correct_answer", "explanation",
    )
    ordering = ("order",)


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ("title", "text", "date", "author", "is_published", "question_count")
    list_filter = ("is_published", "date", "text")
    search_fields = ("title", "description", "text", "author__username")
    list_editable = ("is_published",)
    date_hierarchy = "date"
    inlines = [QuizQuestionInline]
    exclude = ("author",)
    readonly_fields = ("created_at",)
    fieldsets = (
        ("Основна інформація", {
            "fields": ("title", "description", "text", "is_published")
        }),
        ("Публікація", {"fields": ("date", "time", "created_at")}),
        ("Учасники", {"fields": ("participants",), "classes": ("collapse",)}),
    )

    def question_count(self, obj):
        return obj.questions.count()
    question_count.short_description = "Кількість запитань"

    def save_model(self, request, obj, form, change):
        if not obj.author_id:
            obj.author = request.user
        super().save_model(request, obj, form, change)


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ("quiz", "user", "score", "total", "submitted_at")
    list_filter = ("quiz", "submitted_at")
    search_fields = ("quiz__title", "user__username")
    readonly_fields = ("quiz", "user", "score", "total", "submitted_at")
    def has_add_permission(self, request):
        return False


@admin.register(QuizQuestion)
class QuizQuestionAdmin(admin.ModelAdmin):
    list_display = ("text", "quiz", "correct_answer", "order")
    list_filter = ("quiz",)
    search_fields = ("text", "quiz__title")


admin.site.register(UserProfile)
admin.site.register(Profile)
admin.site.register(Like)
