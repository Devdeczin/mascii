# Masciik/_masciik/_core/Scene.py
from .Screen import Screen

class Scene:
    def __init__(self, name, width, height):
        self.name = name
        self.width = width
        self.height = height
        self.entities = []

    def add_entity(self, e):
        self.entities.append(e)
    
    def update(self, dt):
        for e in self.entities:
            e.update(dt)
    
    def render(self, screen: Screen):
        screen.clear()
        for e in self.entities:
            e.draw(screen)

class SceneManager:
    def __init__(self):
        self.scenes = {}
        self.active = None
    
    def add(self, scene):
        self.scenes[scene.name] = scene
    
    def set_active(self, name):
        self.active = self.scenes.get(name)
    
    def get_active(self):
        return self.active