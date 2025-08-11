from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import Usuario

ROLES_PERMITIDOS = ['cliente', 'empleado', 'administrador']


class UsuarioSerializer(serializers.ModelSerializer):
    imagen_url = serializers.SerializerMethodField()
    password = serializers.CharField(
        write_only=True, required=False, validators=[validate_password]
    )

    class Meta:
        model = Usuario
        fields = (
            'id', 'username', 'nombre', 'apellido', 'email', 'telefono',
            'direccion', 'rol', 'imagen', 'imagen_url', 'password'
        )
        read_only_fields = ('id',)

    def get_imagen_url(self, obj):
        request = self.context.get('request')
        return request.build_absolute_uri(obj.imagen.url) if obj.imagen and request else None

    def validate_rol(self, value):
        if value not in ROLES_PERMITIDOS:
            raise serializers.ValidationError(
                f"Rol no válido. Debe ser uno de: {', '.join(ROLES_PERMITIDOS)}"
            )
        return value

    def create(self, validated_data):
        password = validated_data.pop('password', None)
        user = Usuario(**validated_data)
        if password:
            user.set_password(password)
        user.save()
        return user

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        if password:
            instance.set_password(password)
        return super().update(instance, validated_data)


class RegistroUsuarioSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = Usuario
        fields = [
            'username', 'email', 'nombre', 'apellido', 'telefono',
            'direccion', 'rol', 'imagen', 'password', 'password2'
        ]
        extra_kwargs = {'rol': {'read_only': True}}

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Las contraseñas no coinciden"})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        password = validated_data.pop('password')
        validated_data['rol'] = 'cliente'
        user = Usuario(**validated_data)
        user.set_password(password)
        user.save()
        return user
