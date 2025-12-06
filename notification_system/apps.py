from django.apps import AppConfig
from flask import Flask, render_template, request


class NotificationSystemConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'notification_system'
