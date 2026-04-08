import numpy as np

puntos_3d = np.array([
    [0, 0, 0],
    [35, 0, 0],
    [0, 23, 0],
    [0, 0, 12],
    [35, 0, 12],
    [0, 23, 12],
    [35, 23, 12]
])

puntos_2d = np.array([
    [500, 550],
    [820, 430],
    [250, 460],
    [500, 350],
    [820, 230],
    [250, 260],
    [570, 140]
])

def dlt_calibracion(obj_points, img_points):
    A = []
    for i in range(len(obj_points)):
        X, Y, Z = obj_points[i]
        u, v = img_points[i]
        
        A.append([-X, -Y, -Z, -1, 0, 0, 0, 0, u*X, u*Y, u*Z, u])
        A.append([0, 0, 0, 0, -X, -Y, -Z, -1, v*X, v*Y, v*Z, v])
        
    A = np.array(A)
    U, S, Vh = np.linalg.svd(A)
    L = Vh[-1, :]
    P = L.reshape(3, 4)
    return P

print("--- Ejecutando Método DLT ---")
Matriz_P = dlt_calibracion(puntos_3d, puntos_2d)

print("\nLa Matriz de la Cámara (P) es:")
np.set_printoptions(suppress=True, precision=6)
print(Matriz_P)
