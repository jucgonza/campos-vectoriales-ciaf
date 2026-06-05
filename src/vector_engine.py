import numpy as np
from scipy import integrate

# Integrantes : Juan Carlos González Ruiz - 1087560642
# CIAF 2026

# ============================================================
# FUNCION 1: Teorema de Green - Ejercicio 1
# ============================================================
def green_circulo (R =2.0) :
    """
    Calcula la integral de Green de (x^2 -y ^3) dx + (x ^3+ y ^2) dy
    sobre el circulo de radio R.
    Qx - Py = 3x^2 + 3y^2 = 3(x ^2+ y ^2) = 3r^2 en polares .

    Parámetros:
        R (float): radio del círculo

    Retorna:
        tuple:
            analitico (float): valor esperado
            numérico (flat): valor real de la operación
        
    Excepciones:
        ValueError: si R es negativo o cero
    """

    if R <= 0:
        raise ValueError("[ GREEN ERROR ] No puede ingresar un radio negativo o cero")

    # Integral doble en polares : 3*r^2 * r dr dtheta
    def integrando (r , theta ):
        return 3 * r **2 * r # 3(x ^2+ y ^2) * jacobiano

    resultado , _ = integrate . dblquad (
        integrando ,
        0, 2* np .pi , # theta
        0, R # r
    )
    analitico = 24 * np . pi
    print (f"[ GREEN ] Analitico : 24* pi = { analitico:.6f}")
    print (f"[ GREEN ] Numerico : { resultado:.6f}")
    print (f"[ GREEN ] Error : { abs ( resultado - analitico ):.2e}")
    return analitico, resultado


# ============================================================
# FUNCION 2: Campo conservativo - Ejercicio 2
# ============================================================
def campo_conservativo (A =(0 ,0 ,0) , B =(1 ,2 ,1) ):
    """
    Para F = (2 xy+z^2 , x^2 , 2xz).
    Verifica conservatividad , halla phi y calcula W= phi (B)-phi (A).

    Parámetros:
        A (tuple): punto inicial (x, y, z)
        B (tuple): punto final (x, y, z)

    Retorna:
        tuple:
            analitico (float): valor esperado
            numérico (flat): valor real de la operación
    """
    def phi (x , y , z ):
        return x **2 * y + x * z **2 # funcion potencial

    # Verificar curl F = 0 en punto de prueba
    x0 , y0 , z0 = 1.0 , 1.0 , 1.0
    curl_i = 0 - 0 # dR/dy - dQ/dz
    curl_j = 2* z0 - 2* z0 # dP/dz - dR/dx
    curl_k = 2* x0 - 2* x0 # dQ/dx - dP/dy
    es_conservativo = ( curl_i == 0 and curl_j == 0 and curl_k == 0)

    W = phi (* B ) - phi (* A)
    analitico = 3.0
    print (f"\n[ CONSERV ] curl (F) = ({ curl_i }, { curl_j }, { curl_k })")
    print (f"[ CONSERV ] Es conservativo : { es_conservativo }")
    print (f"[ CONSERV ] phi (x,y,z) = x ^2* y + x*z^2")
    print (f"[ CONSERV ] W = phi {B} - phi {A} = {W:.4f} J")
    print (f"[ CONSERV ] Analitico : { analitico:.4f} J")
    return analitico, W

# ============================================================
# FUNCION 3: Teorema de Stokes - Ejercicio 3
# ============================================================
def stokes_circulo (R =2.0 , n =800) :
    """
    Para F=(z,x,y) y C: circulo x ^2+ y ^2= R^2 , z =0.
    curl (F)=(1 ,1 ,1) , n=k --> ( curl F).k = 1 --> integral = area .

    Parámetros:
        R (float): radio del círculo
        n (int): número de puntos para discretización

    Retorna:
        tuple:
            analitico (float): valor esperado
            numérico (flat): valor real de la operación
        
    Excepciones:
        ValueError: si R es negativo o cero
    """

    if R <= 0:
        raise ValueError("[ STOKES ERROR ] No puede ingresar un radio negativo o cero")

    # Stokes : ( curl F).n = (1 ,1 ,1) .(0 ,0 ,1) = 1 sobre el disco
    stokes = np . pi * R **2

    # Verificacion directa de la integral de linea
    t = np . linspace (0 , 2* np .pi , n )
    x = R* np . cos (t ); y = R* np . sin (t) ; z = np . zeros ( n)
    dx = np . gradient (x , t); dy = np . gradient (y , t)
    dz = np . zeros (n)
    # F = (z, x, y) sobre la curva : Fx =0 , Fy=x, Fz=y
    linea = np.trapezoid(z* dx + x* dy + y* dz , t)
    analitico = 4 * np . pi

    print (f"\n[ STOKES ] curl (F) = (1 ,1 ,1); n = k = (0 ,0 ,1)")
    print (f"[ STOKES ] ( curl F).n = 1 --> integral = area disco ")
    print (f"[ STOKES ] Stokes ( area *1) : { stokes:.6f}")
    print (f"[ STOKES ] Linea directa : { linea:.6f}")
    print (f"[ STOKES ] Analitico 4* pi: { analitico:.6f}")
    return analitico, stokes

def tabla_resultados(green_num, green_ana,
                     cons_num, cons_ana,
                     stokes_num, stokes_ana):
    """
    Genera una tabla comparativa de resultados numéricos y analíticos.

    La función muestra los resultados de tres métodos:
        - Teorema de Green
        - Campo conservativo
        - Teorema de Stokes

    Para cada caso se presenta:
        - Valor numérico (aproximación computacional)
        - Valor analítico (solución exacta)
        - Error relativo porcentual

    Parámetros:
        green_num (float): resultado numérico del método de Green
        green_ana (float): resultado analítico del método de Green
        cons_num (float): resultado numérico del campo conservativo
        cons_ana (float): resultado analítico del campo conservativo
        stokes_num (float): resultado numérico del teorema de Stokes
        stokes_ana (float): resultado analítico del teorema de Stokes

    Retorna:
        None

    Salida:
        Imprime en consola una tabla formateada con los resultados y errores relativos.
    """

    def error_relativo(num, ana):
        return abs((num - ana) / ana) * 100

    print("\n" + "=" * 70)
    print(" TABLA COMPARATIVA DE RESULTADOS ")
    print("=" * 70)

    print(f"{'Método':<20}{'Numérico':>15}{'Analítico':>15}{'Error %':>15}")
    print("-" * 70)

    print(f"{'GREEN':<20}{green_num:>15.6f}{green_ana:>15.6f}{error_relativo(green_num, green_ana):>15.6f}")

    print(f"{'CONSERV':<20}{cons_num:>15.6f}{cons_ana:>15.6f}{error_relativo(cons_num, cons_ana):>15.6f}")

    print(f"{'STOKES':<20}{stokes_num:>15.6f}{stokes_ana:>15.6f}{error_relativo(stokes_num, stokes_ana):>15.6f}")

    print("=" * 70)

# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    print ("=" * 52)
    print (" CAMPOS VECTORIALES VIVOS - CIAF 2026 ")
    print ("=" * 52)
    try:

        green_ana, green_num = green_circulo(R =2.0)
        cons_ana, cons_num = campo_conservativo()
        stokes_ana, stokes_num = stokes_circulo( R =2.0)
        print ("\n[OK] Verificacion completada .")
        print ("[OK] Ejecute visualizacion .py para las graficas .")

        tabla_resultados(
            green_num, green_ana,
            cons_num, cons_ana,
            stokes_num, stokes_ana
        )
    except ValueError as e:
        print(e)