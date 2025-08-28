{{ ... }}

@admin.register(Idea)
class IdeaAdmin(admin.ModelAdmin):
    list_display = ('title', 'submitted_by', 'team', 'status_badge', 'created_at', 'reviewed_at')
    list_filter = ('status', 'team', 'created_at', 'reviewed_at')
    search_fields = ('title', 'description', 'benefits', 'submitted_by__username', 'submitted_by__first_name', 'submitted_by__last_name')
    readonly_fields = ('created_at', 'updated_at', 'reviewed_at')
    list_select_related = ('submitted_by', 'team', 'reviewed_by')
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('title', 'description', 'benefits', 'status')
        }),
        ('Contexte', {
            'fields': ('team', 'submitted_by', 'reviewed_by', 'review_notes')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at', 'reviewed_at'),
            'classes': ('collapse',)
        }),
    )
    
    def status_badge(self, obj):
        from django.utils.html import format_html
        status_colors = {
            'pending': 'secondary',
            'in_review': 'info',
            'accepted': 'success',
            'rejected': 'danger',
            'implemented': 'primary',
        }
        return format_html(
            '<span class="badge bg-{}">{}</span>',
            status_colors.get(obj.status, 'secondary'),
            obj.get_status_display()
        )
    status_badge.short_description = 'Statut'
    status_badge.admin_order_field = 'status'
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        # Les chefs d'équipe ne voient que les idées de leurs équipes
        if hasattr(request.user, 'leading_teams'):
            return qs.filter(team__in=request.user.leading_teams.all())
        # Les utilisateurs normaux ne voient que leurs propres idées
        return qs.filter(submitted_by=request.user)
    
    def save_model(self, request, obj, form, change):
        # Définir automatiquement l'utilisateur qui a effectué la révision
        if 'status' in form.changed_data or 'review_notes' in form.changed_data:
            obj.reviewed_by = request.user
            if not obj.reviewed_at:
                from django.utils import timezone
                obj.reviewed_at = timezone.now()
        super().save_model(request, obj, form, change)
    
    def get_readonly_fields(self, request, obj=None):
        # Empêcher la modification de certaines informations après la création
        if obj:  # Si l'objet existe déjà
            return self.readonly_fields + ('submitted_by', 'team')
        return self.readonly_fields
    
    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        # Filtrer les équipes disponibles selon le rôle de l'utilisateur
        if not request.user.is_superuser and 'team' in form.base_fields:
            if hasattr(request.user, 'leading_teams'):
                form.base_fields['team'].queryset = request.user.leading_teams.all()
            else:
                form.base_fields['team'].queryset = Team.objects.none()
        return form
    
    def has_change_permission(self, request, obj=None):
        if obj is None:
            return super().has_change_permission(request, obj)
        # Seul l'auteur, un chef d'équipe ou un admin peut modifier
        return (request.user.is_superuser or 
                obj.submitted_by == request.user or 
                (hasattr(request.user, 'leading_teams') and 
                 obj.team in request.user.leading_teams.all()))
    
    def has_delete_permission(self, request, obj=None):
        if obj is None:
            return super().has_delete_permission(request, obj)
        # Seul l'auteur ou un admin peut supprimer
        return request.user.is_superuser or obj.submitted_by == request.user

{{ ... }}
