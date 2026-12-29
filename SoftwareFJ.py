#Sistema Software FJ - Programación 213023, Fase 4.
#Estudiante 1: Juan Sebastian Rojas Romero
#Estudiante 2:
#Estudiante 3:
#Estudiante 4:
#Estudiante 5:
#Grupo: 55

import logging  # Módulo estándar para generar registros
import math  # Para detectar infinitos y NaN
import re  # Expresiones regulares para validar textos
from abc import ABC, abstractmethod  # Herramientas de abstracción
from abc import abstractmethod  # Para métodos abstractos
import io  # Texto en memoria
import tkinter as tk  # Ventanas y controles
from contextlib import redirect_stdout  # Captura lo que imprime el sistema
from tkinter import ttk  # Controles con mejor apariencia

# 1. EXCEPCIONES PERSONALIZADAS

class ErrorSistema(Exception):  # Clase base: permite capturar todos los errores propios
    pass  # No necesita lógica adicional


class DatoInvalidoError(ErrorSistema):  # Datos vacíos, mal formados o fuera de rango
    pass  # Hereda el comportamiento de la base


class ServicioNoDisponibleError(ErrorSistema):  # El servicio está fuera de operación
    pass  # Hereda el comportamiento de la base


class OperacionNoPermitidaError(ErrorSistema):  # Acción incompatible con el estado actual
    pass  # Hereda el comportamiento de la base


class CalculoInconsistenteError(ErrorSistema):  # Un costo no se pudo calcular correctamente
    pass  # Hereda el comportamiento de la base
