# src/models/employee.py
class Employee:
    def __init__(self, name, position, email=None):
        self.name = name
        self.position = position
        self.email = email
        self.children = []
        self.parent = None
    
    def add_child(self, child):
        child.parent = self
        self.children.append(child)
    
    def is_root(self):
        return self.parent is None
    
    def is_leaf(self):
        return len(self.children) == 0
    
    def get_depth(self):
        depth = 0
        current = self
        while current.parent:
            depth += 1
            current = current.parent
        return depth
    
    def get_full_hierarchy(self):
        hierarchy = []
        current = self
        while current:
            hierarchy.insert(0, current.position)
            current = current.parent
        return hierarchy
    
    def get_email(self):
        return self.email
    
    def __str__(self):
        return f"{self.position}: {self.name}"