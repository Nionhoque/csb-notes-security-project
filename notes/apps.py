from django.apps import AppConfig


class NotesConfig(AppConfig):
    name = 'notes'

    # vulnerability: epäonnistuneita kirjautumisyrityksiä ei lokiteta, brute force jää huomaamatta
    # fix: def ready(self): import notes.signals