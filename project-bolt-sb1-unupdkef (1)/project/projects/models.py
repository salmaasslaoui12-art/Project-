{{ ... }}

class Idea(models.Model):
    STATUS_CHOICES = (
        ('pending', 'En attente'),
        ('in_review', 'En cours d\'examen'),
        ('accepted', 'Acceptée'),
        ('rejected', 'Rejetée'),
        ('implemented', 'Implémentée'),
    )
    
    title = models.CharField('Titre', max_length=200)
    description = models.TextField('Description')
    benefits = models.TextField('Bénéfices attendus')
    status = models.CharField('Statut', max_length=20, choices=STATUS_CHOICES, default='pending')
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='ideas', verbose_name='Équipe')
    submitted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, 
                                   related_name='submitted_ideas', verbose_name='Proposé par')
    reviewed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, 
                                  null=True, blank=True, related_name='reviewed_ideas', 
                                  verbose_name='Évalué par')
    review_notes = models.TextField('Notes d\'évaluation', blank=True)
    created_at = models.DateTimeField('Date de création', auto_now_add=True)
    updated_at = models.DateTimeField('Dernière mise à jour', auto_now=True)
    reviewed_at = models.DateTimeField('Date d\'évaluation', null=True, blank=True)

    class Meta:
        verbose_name = 'Idée'
        verbose_name_plural = 'Idées'
        ordering = ['-created_at']

    def __str__(self):
        return self.title
        
    def get_status_color(self):
        """Retourne la couleur Bootstrap en fonction du statut"""
        status_colors = {
            'pending': 'secondary',
            'in_review': 'info',
            'accepted': 'success',
            'rejected': 'danger',
            'implemented': 'primary',
        }
        return status_colors.get(self.status, 'secondary')
    
    def get_status_icon(self):
        """Retourne l'icône Font Awesome en fonction du statut"""
        status_icons = {
            'pending': 'clock',
            'in_review': 'search',
            'accepted': 'check-circle',
            'rejected': 'times-circle',
            'implemented': 'check-double',
        }
        return status_icons.get(self.status, 'question-circle')
    
    def can_edit(self, user):
        """Vérifie si l'utilisateur peut modifier cette idée"""
        return user == self.submitted_by or user.role in ['admin', 'team_leader']
    
    def can_review(self, user):
        """Vérifie si l'utilisateur peut évaluer cette idée"""
        return user.role in ['admin', 'team_leader'] and user in self.team.leaders.all()
    
    def save(self, *args, **kwargs):
        """Surcharge de la méthode save pour mettre à jour la date d'évaluation"""
        if self.reviewed_by and not self.reviewed_at:
            self.reviewed_at = timezone.now()
        super().save(*args, **kwargs)

{{ ... }}
