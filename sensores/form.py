from django import forms
from sensores.models import Motor, Sensor, SensorMotor, DadosSensor

class MotorForm(forms.ModelForm):
    class Meta: 
        fields = ['Marca', 'Modelo', 'Potencia', 'Descricao']
        labels = {
            'Marca': 'Marca do Motor',
            'Modelo': 'Modelo do Motor',
            'Potencia': 'Potência do Motor (W)',
            'Descricao': 'Descrição do Motor',
        }

class SensorForm(forms.ModelForm):
    class Meta:
        fields = ['Nome', 'Tipo']
        labels = {
            'Nome': 'Nome do Sensor',
            'Tipo': 'Tipo do Sensor',
        }

class SensorMotorForm(forms.ModelForm):
    class Meta:
        fields = ['MotorId', 'SensorId']
        labels = {
            'MotorId': 'Motor',
            'SensorId': 'Sensor',
        }

class DadosSensorForm(forms.ModelForm):
    class Meta:
        fields = ['MotorId', 'SensorId', 'Valor']
        labels = {
            'MotorId': 'Motor',
            'SensorId': 'Sensor',
            'Valor': 'Valor do Sensor',
        }