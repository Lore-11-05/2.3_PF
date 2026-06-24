# src/utils/display_utils.py
import os

class Colors:
    """Colores para la terminal"""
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
    UNDERLINE = '\033[4m'
    END = '\033[0m'

class DisplayUtils:
    @staticmethod
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def print_header(text):
        print(f"\n{Colors.BOLD}{Colors.GREEN}{'='*60}")
        print(f"{text}")
        print(f"{'='*60}{Colors.END}")
    
    @staticmethod
    def print_subheader(text):
        print(f"\n{Colors.BOLD}{Colors.CYAN}{text}{Colors.END}")
    
    @staticmethod
    def print_success(text):
        print(f"{Colors.GREEN}✓ {text}{Colors.END}")
    
    @staticmethod
    def print_error(text):
        print(f"{Colors.RED}✗ {text}{Colors.END}")
    
    @staticmethod
    def print_info(text):
        print(f"{Colors.BLUE}ℹ {text}{Colors.END}")
    
    @staticmethod
    def print_warning(text):
        print(f"{Colors.YELLOW}⚠ {text}{Colors.END}")
    
    @staticmethod
    def print_tree(node, prefix="", is_last=True, level=0):
        """Imprime el árbol de manera gráfica"""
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
        DisplayUtils.print_subheader("ESTADÍSTICAS DE LA ORGANIZACIÓN")
        print(f"Total de empleados: {Colors.YELLOW}{stats['total_empleados']}{Colors.END}")
        print(f"Promedio de empleados por área: {Colors.YELLOW}{stats['promedio_por_area']}{Colors.END}")
        print(f"Profundidad máxima: {Colors.YELLOW}{stats['profundidad_maxima']}{Colors.END} niveles")
        print(f"Número de áreas: {Colors.YELLOW}{stats['num_areas']}{Colors.END}")
    
    @staticmethod
    def print_list_comparison(list_data):
        DisplayUtils.print_subheader("REPRESENTACIÓN COMO LISTA")
        print(f"{Colors.GRAY}Posición | Posición | Nombre | Profundidad | Email{Colors.END}")
        print(f"{Colors.GRAY}{'-'*60}{Colors.END}")
        
        for i, item in enumerate(list_data, 1):
            email_str = item['email'] if item['email'] else f"{Colors.RED}Sin email{Colors.END}"
            print(f"{i}. {item['position']} | {item['name']} | Nivel {item['depth']} | {email_str}")
    
    @staticmethod
    def print_employees_without_email(employees):
        DisplayUtils.print_subheader("EMPLEADOS SIN CORREO ELECTRÓNICO")
        if not employees:
            DisplayUtils.print_success("Todos los empleados tienen correo registrado.")
        else:
            for emp in employees:
                DisplayUtils.print_error(f"{emp.position}: {emp.name}")
    
    @staticmethod
    def print_comparison_analysis(comparison_data):
        DisplayUtils.print_subheader("ANÁLISIS COMPARATIVO: ÁRBOL vs LISTA")
        
        print(f"\n{Colors.BOLD}ÁRBOL:{Colors.END}")
        for ventaja in comparison_data['comparison']['tree']['ventajas']:
            print(f"  {Colors.GREEN}✓{Colors.END} {ventaja}")
        
        print(f"\n{Colors.BOLD}LISTA:{Colors.END}")
        for ventaja in comparison_data['comparison']['list']['ventajas']:
            print(f"  {Colors.GREEN}✓{Colors.END} {ventaja}")
        
        print(f"\n{Colors.BOLD}DESVENTAJAS:{Colors.END}")
        print(f"{Colors.RED}Árbol:{Colors.END}")
        for desventaja in comparison_data['comparison']['tree']['desventajas']:
            print(f"  {Colors.RED}✗{Colors.END} {desventaja}")
        
        print(f"{Colors.RED}Lista:{Colors.END}")
        for desventaja in comparison_data['comparison']['list']['desventajas']:
            print(f"  {Colors.RED}✗{Colors.END} {desventaja}")