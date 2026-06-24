# src/services/tree_service.py
from models.employee import Employee
from models.organization_tree import OrganizationTree

class TreeService:
    def build_organizational_tree(self):
        tree = OrganizationTree()
        
        # Director General
        director = Employee(
            'Ana Martínez',
            'Directora General',
            'ana.martinez@empresa.com'
        )
        tree.set_root(director)
        
        # Gerentes
        gerentes = [
            Employee('Carlos Rodríguez', 'Gerente de Ventas', 'carlos.rodriguez@empresa.com'),
            Employee('María González', 'Gerente de Marketing', 'maria.gonzalez@empresa.com'),
            Employee('José Pérez', 'Gerente de Operaciones', 'jose.perez@empresa.com')
        ]
        
        for gerente in gerentes:
            director.add_child(gerente)
        
        # Datos de supervisores y empleados
        supervisor_data = {
            'Gerente de Ventas': [
                {'name': 'Luis Fernández', 'position': 'Supervisor Ventas Norte', 'email': 'luis.fernandez@empresa.com'},
                {'name': 'Laura Sánchez', 'position': 'Supervisor Ventas Sur', 'email': None}
            ],
            'Gerente de Marketing': [
                {'name': 'Pedro Ramírez', 'position': 'Supervisor Marketing Digital', 'email': 'pedro.ramirez@empresa.com'},
                {'name': 'Sofía Torres', 'position': 'Supervisor Marketing Tradicional', 'email': None}
            ],
            'Gerente de Operaciones': [
                {'name': 'Miguel Ángel', 'position': 'Supervisor Producción', 'email': 'miguel.angel@empresa.com'},
                {'name': 'Elena Castro', 'position': 'Supervisor Logística', 'email': 'elena.castro@empresa.com'}
            ]
        }
        
        empleados_data = {
            'Supervisor Ventas Norte': [
                {'name': 'Juan Gómez', 'position': 'Vendedor', 'email': 'juan.gomez@empresa.com'},
                {'name': 'Ana López', 'position': 'Vendedor', 'email': None}
            ],
            'Supervisor Ventas Sur': [
                {'name': 'Roberto Díaz', 'position': 'Vendedor', 'email': 'roberto.diaz@empresa.com'},
                {'name': 'Carmen Ruiz', 'position': 'Vendedor', 'email': 'carmen.ruiz@empresa.com'}
            ],
            'Supervisor Marketing Digital': [
                {'name': 'David Ortiz', 'position': 'Analista SEO', 'email': 'david.ortiz@empresa.com'},
                {'name': 'Elena Muñoz', 'position': 'Especialista SEM', 'email': None}
            ],
            'Supervisor Marketing Tradicional': [
                {'name': 'Francisco Mora', 'position': 'Diseñador Gráfico', 'email': 'francisco.mora@empresa.com'},
                {'name': 'Patricia Vega', 'position': 'Community Manager', 'email': 'patricia.vega@empresa.com'}
            ],
            'Supervisor Producción': [
                {'name': 'Antonio Flores', 'position': 'Operario', 'email': None},
                {'name': 'Isabel Romero', 'position': 'Operario', 'email': 'isabel.romero@empresa.com'}
            ],
            'Supervisor Logística': [
                {'name': 'Javier Méndez', 'position': 'Coordinador', 'email': 'javier.mendez@empresa.com'},
                {'name': 'Rosa Peña', 'position': 'Analista', 'email': 'rosa.pena@empresa.com'}
            ]
        }
        
        # Construir jerarquía
        for gerente in gerentes:
            supervisores = supervisor_data.get(gerente.position, [])
            for sup_data in supervisores:
                supervisor = Employee(sup_data['name'], sup_data['position'], sup_data['email'])
                gerente.add_child(supervisor)
                
                empleados = empleados_data.get(sup_data['position'], [])
                for emp_data in empleados:
                    empleado = Employee(emp_data['name'], emp_data['position'], emp_data['email'])
                    supervisor.add_child(empleado)
        
        tree.update_stats()
        return tree
    
    def calculate_statistics(self, tree):
        areas = tree.get_employees_by_area()
        total_por_area = 0
        num_areas = len(areas)
        
        for empleados in areas.values():
            total_por_area += len(empleados)
        
        return {
            'total_empleados': tree.total_employees,
            'promedio_por_area': round(total_por_area / num_areas, 2) if num_areas > 0 else 0,
            'profundidad_maxima': tree.max_depth,
            'num_areas': num_areas
        }