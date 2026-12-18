from django.core.exceptions import ValidationError


def validar_tamanho_arquivo(value):
    limite = 10*1024*1024

    if value.size > limite:
        raise ValidationError("O tamanho do arquivo não pode ultrapassar 10mb")


