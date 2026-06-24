# src/services/comparison_service.py

class ComparisonService:
    @staticmethod
    def compare_structures(tree):
        """Compara la representación como árbol vs lista"""
        comparison = {
            'tree': {
                'ventajas': [
                    'Representa jerarquías naturalmente',
                    'Navegación intuitiva (padre → hijos)',
                    'Operaciones eficientes para búsqueda jerárquica',
                    'Muestra claramente los niveles de autoridad'
                ],
                'desventajas': [
                    'Mayor complejidad de implementación',
                    'Requiere más memoria que una lista',
                    'Operaciones de búsqueda lineal más lentas'
                ]
            },
            'list': {
                'ventajas': [
                    'Simple y fácil de implementar',
                    'Fácil de iterar y procesar secuencialmente',
                    'Menor uso de memoria',
                    'Búsqueda rápida por índice'
                ],
                'desventajas': [
                    'No muestra jerarquías claramente',
                    'Difícil navegar relaciones padre-hijo',
                    'No representa la estructura organizacional',
                    'Operaciones de inserción/eliminación costosas'
                ]
            }
        }
        
        # Datos de ejemplo
        list_data = tree.to_list()
        
        return {
            'comparison': comparison,
            'list_data': list_data,
            'total_employees': tree.total_employees,
            'max_depth': tree.max_depth
        }
    
    @staticmethod
    def analyze_use_cases():
        """Analiza cuándo usar cada estructura"""
        return {
            'usar_arbol': [
                'Representar jerarquías organizacionales',
                'Sistemas de archivos y directorios',
                'Estructuras de categorías y subcategorías',
                'Árboles genealógicos',
                'Organigramas empresariales',
                'Estructuras de menús anidados'
            ],
            'usar_lista': [
                'Listas simples de elementos',
                'Colas y pilas',
                'Datos secuenciales sin relaciones',
                'Listas de tareas pendientes',
                'Historial de acciones',
                'Inventarios básicos'
            ]
        }