# main.py - Organizational Tree Explorer (Versión COMPLETA)
# Incluye TODOS los requisitos de la actividad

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
        self.employees_by_area = {}  # Para promedio por área
    
    def set_root(self, employee):
        self.root = employee
        self.update_stats()
    
    def update_stats(self):
        self.total_employees = self.count_employees(self.root)
        self.max_depth = self.calculate_max_depth(self.root)
        self.employees_by_area = self.get_employees_by_area()
    
    def count_employees(self, node):
        """Cuenta recursivamente el total de empleados"""
        if not node:
            return 0
        count = 1
        for child in node.children:
            count += self.count_employees(child)
        return count
    
    def calculate_max_depth(self, node, depth=0):
        """Calcula recursivamente la profundidad máxima"""
        if not node:
            return depth
        max_depth = depth
        for child in node.children:
            child_depth = self.calculate_max_depth(child, depth + 1)
            max_depth = max(max_depth, child_depth)
        return max_depth
    
    def find_employee(self, name, node=None):
        """Busca un empleado por nombre (recursivo)"""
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
        """Identifica empleados sin correo (recursivo)"""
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
        """Obtiene los niveles de la organización"""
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
    
    def get_employees_by_area(self):
        """Calcula empleados por área"""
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
    
    def get_average_per_area(self):
        """Calcula promedio de empleados por área"""
        areas = self.employees_by_area
        if not areas:
            return 0
        total = sum(len(emps) for emps in areas.values())
        return round(total / len(areas), 2)
    
    def to_list(self):
        """Convierte el árbol a lista para comparación"""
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
        """Construye la jerarquía completa de la empresa"""
        tree = OrganizationTree()
        
        # 1. Director General
        director = Employee('Ana Martínez', 'Directora General', 'ana.martinez@empresa.com')
        tree.set_root(director)
        
        # 2. Tres Gerentes
        gerentes = [
            Employee('Carlos Rodríguez', 'Gerente de Ventas', 'carlos.rodriguez@empresa.com'),
            Employee('María González', 'Gerente de Marketing', 'maria.gonzalez@empresa.com'),
            Employee('José Pérez', 'Gerente de Operaciones', 'jose.perez@empresa.com')
        ]
        
        for gerente in gerentes:
            director.add_child(gerente)
        
        # 3. Dos Supervisores por Gerente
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
        
        # 4. Dos Empleados por Supervisor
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
        
        # Construir la jerarquía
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
        """Calcula todas las estadísticas requeridas"""
        levels = tree.get_levels()
        return {
            'total_empleados': tree.total_employees,
            'profundidad_maxima': tree.max_depth,
            'numero_niveles': len(levels),
            'empleados_por_area': tree.employees_by_area,
            'promedio_por_area': tree.get_average_per_area(),
            'empleados_sin_email': len(tree.find_employees_without_email())
        }

# ==================== DISPLAY UTILS ====================
class DisplayUtils:
    @staticmethod
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_tree(node, prefix="", is_last=True, level=0):
        """Muestra gráficamente la estructura organizacional"""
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
        """Muestra estadísticas generales"""
        print(f"\n{Colors.BOLD}{Colors.CYAN}=== ESTADÍSTICAS GENERALES ==={Colors.END}")
        print(f"{Colors.WHITE}Total de empleados:{Colors.END} {Colors.YELLOW}{stats['total_empleados']}{Colors.END}")
        print(f"{Colors.WHITE}Profundidad máxima:{Colors.END} {Colors.YELLOW}{stats['profundidad_maxima']}{Colors.END} niveles")
        print(f"{Colors.WHITE}Número de niveles:{Colors.END} {Colors.YELLOW}{stats['numero_niveles']}{Colors.END}")
        print(f"{Colors.WHITE}Promedio de empleados por área:{Colors.END} {Colors.YELLOW}{stats['promedio_por_area']}{Colors.END}")
        print(f"{Colors.WHITE}Empleados sin email:{Colors.END} {Colors.RED}{stats['empleados_sin_email']}{Colors.END}")
        
        print(f"\n{Colors.BOLD}{Colors.CYAN}=== EMPLEADOS POR ÁREA ==={Colors.END}")
        for area, empleados in stats['empleados_por_area'].items():
            print(f"  {Colors.GREEN}{area}:{Colors.END} {len(empleados)} empleados")
            for emp in empleados:
                print(f"    └── {emp.position}: {emp.name}")
    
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
            print("1. Mostrar estructura organizacional (gráfica)")
            print("2. Buscar empleado por nombre")
            print("3. Contar total de empleados")
            print("4. Ver niveles de la organización")
            print("5. Empleados sin correo electrónico")
            print("6. Ver estadísticas generales")
            print("7. Comparar Árbol vs Lista")
            print("8. Reporte Final")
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
            elif option == '8':
                self.show_final_report()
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
        print(f"  {Colors.GRAY}• 1 Director General{Colors.END}")
        print(f"  {Colors.GRAY}• 3 Gerentes{Colors.END}")
        print(f"  {Colors.GRAY}• 6 Supervisores{Colors.END}")
        print(f"  {Colors.GRAY}• 12 Empleados{Colors.END}")
        print(f"  {Colors.GRAY}• {self.tree.total_employees} Total{Colors.END}")
    
    def show_levels(self):
        levels = self.tree.get_levels()
        print(f"\n{Colors.BOLD}{Colors.GREEN}=== NIVELES DE LA ORGANIZACIÓN ==={Colors.END}")
        print(f"La organización tiene {Colors.YELLOW}{len(levels)}{Colors.END} niveles")
        print(f"Profundidad máxima: {Colors.YELLOW}{self.tree.max_depth}{Colors.END}")
        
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
        print("✓ Operaciones recursivas eficientes")
        print("✓ Ideal para organigramas")
        
        print(f"\n{Colors.YELLOW}📋 REPRESENTACIÓN COMO LISTA:{Colors.END}")
        list_data = self.tree.to_list()
        print(f"{Colors.GRAY}{'ID':<3} | {'Posición':<25} | {'Nombre':<20} | {'Nivel':<6} | Email{Colors.END}")
        print(f"{Colors.GRAY}{'-'*80}{Colors.END}")
        
        for i, item in enumerate(list_data, 1):
            email_str = item['email'] if item['email'] else f"{Colors.RED}Sin email{Colors.END}"
            print(f"{i:<3} | {item['position']:<25} | {item['name']:<20} | {item['depth']:<6} | {email_str}")
        
        print(f"\n{Colors.BOLD}ANÁLISIS:{Colors.END}")
        print(f"  {Colors.GREEN}✓ El ÁRBOL es más adecuado para representar jerarquías organizacionales{Colors.END}")
        print(f"  {Colors.RED}✗ La LISTA no muestra claramente las relaciones jerárquicas{Colors.END}")
    
    def show_final_report(self):
        """Genera el reporte final con todos los resultados"""
        print(f"\n{Colors.BOLD}{Colors.GREEN}{'='*70}{Colors.END}")
        print(f"{Colors.BOLD}{Colors.GREEN}=== REPORTE FINAL - ORGANIZATIONAL TREE EXPLORER ==={Colors.END}")
        print(f"{Colors.BOLD}{Colors.GREEN}{'='*70}{Colors.END}")
        
        # 1. Estructura
        print(f"\n{Colors.BOLD}1. ESTRUCTURA ORGANIZACIONAL:{Colors.END}")
        print(f"   {Colors.GRAY}• Director General: 1{Colors.END}")
        print(f"   {Colors.GRAY}• Gerentes: 3{Colors.END}")
        print(f"   {Colors.GRAY}• Supervisores: 6 (2 por gerente){Colors.END}")
        print(f"   {Colors.GRAY}• Empleados: 12 (2 por supervisor){Colors.END}")
        
        # 2. Datos
        print(f"\n{Colors.BOLD}2. DATOS DE LA ORGANIZACIÓN:{Colors.END}")
        print(f"   Total de empleados: {Colors.YELLOW}{self.stats['total_empleados']}{Colors.END}")
        print(f"   Niveles jerárquicos: {Colors.YELLOW}{self.stats['numero_niveles']}{Colors.END}")
        print(f"   Profundidad máxima: {Colors.YELLOW}{self.stats['profundidad_maxima']}{Colors.END}")
        print(f"   Promedio por área: {Colors.YELLOW}{self.stats['promedio_por_area']}{Colors.END}")
        print(f"   Empleados sin email: {Colors.RED}{self.stats['empleados_sin_email']}{Colors.END}")
        
        # 3. Empleados sin email
        sin_email = self.tree.find_employees_without_email()
        print(f"\n{Colors.BOLD}3. EMPLEADOS SIN CORREO:{Colors.END}")
        if sin_email:
            for emp in sin_email:
                print(f"   {Colors.RED}✗ {emp.position}: {emp.name}{Colors.END}")
        else:
            print(f"   {Colors.GREEN}✓ Todos tienen correo{Colors.END}")
        
        # 4. Comparación
        print(f"\n{Colors.BOLD}4. COMPARACIÓN ÁRBOL vs LISTA:{Colors.END}")
        print(f"   {Colors.GREEN}ÁRBOL:{Colors.END}")
        print(f"   ✓ Representa jerarquías naturalmente")
        print(f"   ✓ Navegación intuitiva (padre → hijos)")
        print(f"   ✓ Muestra claramente los niveles de autoridad")
        print(f"   ✓ Operaciones recursivas eficientes")
        print(f"   {Colors.RED}LISTA:{Colors.END}")
        print(f"   ✗ No muestra jerarquías claramente")
        print(f"   ✗ Difícil navegar relaciones padre-hijo")
        print(f"   ✗ No representa la estructura organizacional")
        
        # 5. Conclusión
        print(f"\n{Colors.BOLD}5. CONCLUSIÓN:{Colors.END}")
        print(f"   {Colors.GREEN}✓ La estructura de ÁRBOL es la más adecuada para representar{Colors.END}")
        print(f"   {Colors.GREEN}  jerarquías organizacionales porque:{Colors.END}")
        print(f"   • Permite navegar naturalmente de padres a hijos")
        print(f"   • Muestra visualmente los niveles de autoridad")
        print(f"   • Facilita la búsqueda y el conteo recursivo")
        print(f"   • Representa fielmente la estructura de la empresa")
        
        # 6. Reflexión
        print(f"\n{Colors.BOLD}6. REFLEXIÓN:{Colors.END}")
        print(f"   {Colors.CYAN}¿Qué ventajas ofrece una estructura tipo árbol?{Colors.END}")
        print(f"   • Organización jerárquica natural")
        print(f"   • Navegación eficiente")
        print(f"   • Representación visual clara")
        print(f"   {Colors.CYAN}¿Qué problemas serían difíciles usando listas?{Colors.END}")
        print(f"   • Representar jerarquías")
        print(f"   • Navegar relaciones padre-hijo")
        print(f"   • Calcular niveles de profundidad")
        print(f"   {Colors.CYAN}¿En qué sistemas reales se usa?{Colors.END}")
        print(f"   • Organigramas empresariales")
        print(f"   • Sistemas de archivos")
        print(f"   • Estructuras de categorías")
        print(f"   • Árboles genealógicos")
        
        print(f"\n{Colors.BOLD}{Colors.GREEN}{'='*70}{Colors.END}")
        print(f"{Colors.BOLD}{Colors.GREEN}¡REPORTE COMPLETADO EXITOSAMENTE!{Colors.END}")
        print(f"{Colors.BOLD}{Colors.GREEN}{'='*70}{Colors.END}")

# ==================== EJECUTAR ====================
if __name__ == "__main__":
    app = OrganizationalTreeExplorer()
    app.initialize()