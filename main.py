# main.py - Organizational Tree Explorer
# Versión completa en un solo archivo

import os

# ==================== COLORS ====================
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    GRAY = '\033[90m'
    BOLD = '\033[1m'
    END = '\033[0m'

# ==================== EMPLOYEE ====================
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

# ==================== ORGANIZATION TREE ====================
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
        self._to_list(self.root, result)
        return result
    
    def _to_list(self, node, result):
        if not node:
            return
        result.append({
            'name': node.name,
            'position': node.position,
            'email': node.email,
            'depth': node.get_depth()
        })
        for child in node.children:
            self._to_list(child, result)

# ==================== TREE SERVICE ====================
class TreeService:
    def build_organizational_tree(self):
        tree = OrganizationTree()
        
        # Director General
        director = Employee('Ana Martínez', 'Directora General', 'ana.martinez@empresa.com')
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
        return {
            'total_empleados': tree.total_employees,
            'profundidad_maxima': tree.max_depth
        }

# ==================== DISPLAY UTILS ====================
class DisplayUtils:
    @staticmethod
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_tree(node, prefix="", is_last=True, level=0):
        if not node:
            return ""
        
        colors = [Colors.MAGENTA, Colors.BLUE, Colors.GREEN, Colors.YELLOW, Colors.CYAN, Colors.RED]
        indent = prefix + ("└── " if is_last else "├── ")
        color = colors[level % len(colors)]
        email_str = f" ({node.email})" if node.email else f" {Colors.RED}(Sin email){Colors.END}"
        
        output = f"{indent}{color}{node.position}: {Colors.WHITE}{node.name}{Colors.END}{email_str}\n"
        
        children = node.children
        for i, child in enumerate(children):
            child_prefix = prefix + ("    " if is_last else "│   ")
            output += DisplayUtils.print_tree(child, child_prefix, i == len(children) - 1, level + 1)
        
        return output
    
    @staticmethod
    def print_statistics(stats):
        print(f"\n{Colors.BOLD}{Colors.CYAN}=== ESTADÍSTICAS DE LA ORGANIZACIÓN ==={Colors.END}")
        print(f"Total de empleados: {Colors.YELLOW}{stats['total_empleados']}{Colors.END}")
        print(f"Profundidad máxima: {Colors.YELLOW}{stats['profundidad_maxima']}{Colors.END} niveles")
    
    @staticmethod
    def print_employees_without_email(employees):
        print(f"\n{Colors.BOLD}{Colors.RED}=== EMPLEADOS SIN CORREO ELECTRÓNICO ==={Colors.END}")
        if not employees:
            print(f"{Colors.GREEN}✓ Todos los empleados tienen correo registrado.{Colors.END}")
        else:
            for emp in employees:
                print(f"{Colors.RED}✗ {emp.position}: {emp.name}{Colors.END}")

# ==================== MAIN APP ====================
class OrganizationalTreeExplorer:
    def __init__(self):
        self.tree_service = TreeService()
        self.tree = None
        self.stats = None
    
    def initialize(self):
        DisplayUtils.clear_screen()
        print(f"{Colors.BOLD}{Colors.GREEN}{'='*60}{Colors.END}")
        print(f"{Colors.BOLD}{Colors.GREEN}=== ORGANIZATIONAL TREE EXPLORER ==={Colors.END}")
        print(f"{Colors.BOLD}{Colors.GREEN}{'='*60}{Colors.END}")
        print(f"{Colors.BLUE}ℹ Construyendo estructura organizacional...{Colors.END}")
        
        self.tree = self.tree_service.build_organizational_tree()
        self.stats = self.tree_service.calculate_statistics(self.tree)
        
        self.show_main_menu()
    
    def show_main_menu(self):
        while True:
            print(f"\n{Colors.BOLD}{Colors.CYAN}=== MENÚ PRINCIPAL ==={Colors.END}")
            print("1. Mostrar estructura organizacional")
            print("2. Buscar empleado por nombre")
            print("3. Contar total de empleados")
            print("4. Ver niveles de la organización")
            print("5. Empleados sin correo electrónico")
            print("6. Ver estadísticas generales")
            print("7. Comparar Árbol vs Lista")
            print(f"{Colors.RED}0. Salir{Colors.END}")
            
            option = input("\nSeleccione una opción: ")
            
            if option == '1':
                self.show_structure()
            elif option == '2':
                self.search_employee()
            elif option == '3':
                self.count_employees()
            elif option == '4':
                self.show_levels()
            elif option == '5':
                self.show_employees_without_email()
            elif option == '6':
                self.show_statistics()
            elif option == '7':
                self.compare_structures()
            elif option == '0':
                print(f"\n{Colors.GREEN}✓ ¡Gracias por usar Organizational Tree Explorer!{Colors.END}")
                break
            else:
                print(f"{Colors.RED}✗ Opción inválida. Intente nuevamente.{Colors.END}")
            
            input("\nPresione Enter para continuar...")
    
    def show_structure(self):
        print(f"\n{Colors.BOLD}{Colors.GREEN}=== ESTRUCTURA ORGANIZACIONAL ==={Colors.END}")
        print(DisplayUtils.print_tree(self.tree.root))
    
    def search_employee(self):
        name = input("\nIngrese el nombre del empleado a buscar: ")
        employee = self.tree.find_employee(name)
        
        if employee:
            print(f"\n{Colors.GREEN}✓ Empleado encontrado:{Colors.END}")
            print(f"  Nombre: {employee.name}")
            print(f"  Posición: {employee.position}")
            print(f"  Email: {employee.email or 'No registrado'}")
            print(f"  Jerarquía: {' → '.join(employee.get_full_hierarchy())}")
        else:
            print(f"\n{Colors.RED}✗ No se encontró ningún empleado con el nombre '{name}'{Colors.END}")
    
    def count_employees(self):
        print(f"\n{Colors.BOLD}{Colors.GREEN}=== TOTAL DE EMPLEADOS ==={Colors.END}")
        print(f"La organización tiene {Colors.YELLOW}{self.tree.total_employees}{Colors.END} empleados.")
    
    def show_levels(self):
        levels = self.tree.get_levels()
        print(f"\n{Colors.BOLD}{Colors.GREEN}=== NIVELES DE LA ORGANIZACIÓN ==={Colors.END}")
        print(f"Profundidad máxima: {Colors.YELLOW}{self.tree.max_depth}{Colors.END} niveles")
        
        for i, level in enumerate(levels):
            print(f"\n{Colors.BOLD}Nivel {i}{Colors.END} ({len(level)} empleados):")
            for emp in level:
                print(f"  └── {emp.position}: {emp.name}")
    
    def show_employees_without_email(self):
        employees = self.tree.find_employees_without_email()
        DisplayUtils.print_employees_without_email(employees)
    
    def show_statistics(self):
        DisplayUtils.print_statistics(self.stats)
    
    def compare_structures(self):
        print(f"\n{Colors.BOLD}{Colors.MAGENTA}=== COMPARACIÓN: ÁRBOL vs LISTA ==={Colors.END}")
        
        print(f"\n{Colors.GREEN}📊 ESTRUCTURA DE ÁRBOL:{Colors.END}")
        print("✓ Representa jerarquías naturalmente")
        print("✓ Navegación intuitiva (padre → hijos)")
        print("✓ Muestra claramente los niveles de autoridad")
        
        print(f"\n{Colors.YELLOW}📋 REPRESENTACIÓN COMO LISTA:{Colors.END}")
        list_data = self.tree.to_list()
        print(f"{Colors.GRAY}Posición | Posición | Nombre | Profundidad | Email{Colors.END}")
        print(f"{Colors.GRAY}{'-'*60}{Colors.END}")
        
        for i, item in enumerate(list_data, 1):
            email_str = item['email'] if item['email'] else f"{Colors.RED}Sin email{Colors.END}"
            print(f"{i}. {item['position']} | {item['name']} | Nivel {item['depth']} | {email_str}")

# ==================== EJECUTAR ====================
if __name__ == "__main__":
    app = OrganizationalTreeExplorer()
    app.initialize()