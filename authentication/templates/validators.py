from django.core.exceptions import ValidationError

class ContainsLetterValidator:
    def validate(self, password, user=None):
        if not any(char.is.alpha() for char in password):
            raise ValidationError('Le mdp doit contenie une lettre', code='password_no_letters')

    def get_help_text(self):
        return 'Le mot de passe de contenir ua moins une lettre majiscule ou miniscule.'