# src/models/organization_tree.py
from models.employee import Employee

class OrganizationTree:
    def __init__(self):
        self.root = None
        self.total_employees = 0
        self.max_depth = 0
    
    def set_root(self, employee):
        self.root = employee
        self.update_stats()
    
    def update_stats(self):
        self.total_employees = self.count_employees(self.root)
        self.max_depth = self.calculate_max_depth(self.root)
    
    def count_employees(self, node):
        if not node:
            return 0
        count = 1
        for child in node.children:
            count += self.count_employees(child)
        return count
    
    def calculate_max_depth(self, node, depth=0):
        if not node:
            return depth
        max_depth = depth
        for child in node.children:
            child_depth = self.calculate_max_depth(child, depth + 1)
            max_depth = max(max_depth, child_depth)
        return max_depth
    
    def find_employee(self, name, node=None):
        if node is None:
            node = self.root
        if not node:
            return None
        if node.name == name:
            return node
        for child in node.children:
            result = self.find_employee(name, child)
            if result:
                return result
        return None
    
    def find_employees_without_email(self, node=None, result=None):
        if node is None:
            node = self.root
        if result is None:
            result = []
        if not node:
            return result
        if not node.email:
            result.append(node)
        for child in node.children:
            self.find_employees_without_email(child, result)
        return result
    
    def get_employees_by_area(self):
        areas = {}
        self.traverse_node(self.root, lambda node: self._add_to_areas(areas, node))
        return areas
    
    def _add_to_areas(self, areas, node):
        if node.parent:
            area = node.parent.position
            if area not in areas:
                areas[area] = []
            areas[area].append(node)
    
    def traverse_node(self, node, callback):
        if not node:
            return
        callback(node)
        for child in node.children:
            self.traverse_node(child, callback)
    
    def get_levels(self):
        levels = []
        self._collect_levels(self.root, 0, levels)
        return levels
    
    def _collect_levels(self, node, depth, levels):
        if not node:
            return
        if len(levels) <= depth:
            levels.append([])
        levels[depth].append(node)
        for child in node.children:
            self._collect_levels(child, depth + 1, levels)
    
    def to_list(self):
        result = []
        self.traverse_node(self.root, lambda node: result.append({
            'name': node.name,
            'position': node.position,
            'email': node.email,
            'depth': node.get_depth()
        }))
        return result