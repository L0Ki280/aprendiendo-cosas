import json

class setCurso:
    def __init__(self):
        self.alumnos = {}

    def agregar_alumno(self, nombre, nota):
        if nota <= 7 and nota >= 1:
            self.alumnos[nombre.lower()] = round(nota, 2)
            return True
        else:
            print('Nota invalida')
            return False

    def aprobados(self):
        return {a : n for a, n in self.alumnos.items() if n >= 4}

    def promedio_curso(self):
        if self.alumnos:
            return round(sum(self.alumnos.values()) / len(self.alumnos), 2)
        else:
            return False
    
    def alumno_mejor_nota(self):
        try:
            return max(self.alumnos, key=self.alumnos.get)
        except ValueError:
            return False

    def alumno_peor_nota(self):
        try:
            return min(self.alumnos, key=self.alumnos.get)
        except ValueError:
            return False
    
    def ver_nota_alumno(self, alumno):
        return self.alumnos.get(alumno) #el get te devuelve el valor de la key, o none si no hay nada xd

    def eliminar_alumno(self, alumno):
        if alumno in self.alumnos.keys():
            self.alumnos.pop(alumno)
            return True
        else:
            return False

    def cargar_curso(self):
        try:
            with open('alumnos.json', 'r') as alumnos_json:
                self.alumnos = json.load(alumnos_json)
        except FileNotFoundError:
            print('El archivo no existe')
            self.alumnos = {}
    
    def guardar_curso(self):
        with open('alumnos.json', 'w') as alumnos_json:
            json.dump(self.alumnos, alumnos_json)
    


_4a = setCurso()
_4a.cargar_curso()

estado = 'MENU'
sudo = True


def resumen():
    promedio, max_, min_ = _4a.promedio_curso(), _4a.alumno_mejor_nota(), _4a.alumno_peor_nota()
    if not promedio or not max_ or not min_:
        print('No hay alumnos en este curso')
    else:
        print(f'El promedio del curso es de: {_4a.promedio_curso()}')
        print(f'Mejor Alumno: {_4a.alumno_mejor_nota()}')
        print(f'Peor Alumno: {_4a.alumno_peor_nota()}')
        print(f'Aprobados: {len(_4a.aprobados())}')
        print(f'Reprobados: {len(_4a.alumnos) - len(_4a.aprobados())}')

def listar():
    alumnos = _4a.alumnos.keys()
    print('Los alumnos del curso son:')
    numero = 1
    for v in alumnos:
        print(f'{numero}) {v}')
        numero += 1

def menu():
    print("""
===== MENÚ =====
1) Agregar alumno
2) Ver resumen
3) Ver nota alumno
4) Listar Alumno
5) Eliminar Alumno
6) Salir
""")
    return input(">> ")

def agregar():
    print("""
========================
   AGREGAR ALUMNO
========================
Ingresa los datos del alumno
""")

    nombre = input("Nombre: ").strip().lower()
    nota = input("Nota (1.0 - 7.0): ").strip()

    return nombre, float(nota)

def eliminar():
    print("""
========================
   ELIMINAR ALUMNO
========================
Ingresa el nombre del alumno
""")

    nombre = input("Nombre: ").strip().lower()
    sucess = _4a.eliminar_alumno(nombre)
    if sucess:
        print(f'Se ha eliminado a {nombre.title()}')
    else:
        print('No existe este alumno')



while True:
    _4a.guardar_curso()
    if estado == 'MENU':
        try:
            opcion = menu()
            match int(opcion):
                case 1:
                    if sudo == True:
                        estado = 'AGREGAR'
                    else:
                        print('Solo pueden agregar alumnos los profesores')
                case 2:
                    estado = 'RESUMEN'
                case 3:
                    estado = 'NOTA'
                case 4:
                    estado = 'LISTAR'
                case 5:
                    estado = 'ELIMINAR'
                case 6:
                    estado = 'SALIR'
                case _:
                    print('Opcion invalida, intentalo otra vez')
        except ValueError:
            print('Opcion invalida, intentalo otra vez')

    elif estado == 'AGREGAR':
        nombre, nota = agregar()
        sucess = _4a.agregar_alumno(nombre, nota)
        if sucess:
            print('Se ha agregado el alumno correctamente')
            estado = 'MENU'

    elif estado == 'RESUMEN':
        resumen()
        
        respuesta = input('Desea volver al menu? y/n: ').lower()
        match respuesta:
            case 'y':
                estado = 'MENU'
            case 'n':
                _4a.guardar_curso()
                estado = 'SALIR'
            case _:
                print('Opcion invalida, intentalo otra vez')
    
    elif estado == 'NOTA':
        response = input(f'Ingresa el nombre del estudiante: ').lower().strip()
        nota = _4a.ver_nota_alumno(response)

        if nota is not None:
            estado_ = 'aprobado' if nota >= 4.0 else 'reprobado'
            print(f"La nota de {response} es {nota}, esta {estado_}")
        else:
            print(f"El alumno {response} no existe")
        
        estado = 'MENU'
    
    elif estado == 'ELIMINAR':
        eliminar()
        estado = 'MENU'

    elif estado == 'LISTAR':
        listar()

        respuesta = input('Desea volver al menu? y/n: ').lower()
        match respuesta:
            case 'y':
                estado = 'MENU'
            case 'n':
                _4a.guardar_curso()
                estado = 'SALIR'
            case _:
                print('Opcion invalida, intentalo otra vez')

    elif estado == 'SALIR':
        _4a.guardar_curso()
        break