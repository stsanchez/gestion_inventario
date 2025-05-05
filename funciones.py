from flask import Flask, render_template, request, redirect, url_for
from dotenv import load_dotenv
import os
import psycopg2

load_dotenv()

# Obtener las variables de entorno
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")


def obtener_inventario():
    conn = None
    cursor = None
    try:
        conn = psycopg2.connect(host=DB_HOST, port=DB_PORT, database=DB_NAME, user=DB_USER, password=DB_PASS)
        cursor = conn.cursor()
        cursor.execute("SELECT producto, cantidad FROM inventario ORDER BY producto ASC")
        return cursor.fetchall()
    except psycopg2.Error as e:
        print(f"Error al conectar o consultar la base de datos: {e}")
        return []
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def obtener_equipos():
    conn = None
    cursor = None
    try:
        conn = psycopg2.connect(host=DB_HOST, port=DB_PORT, database=DB_NAME, user=DB_USER, password=DB_PASS)
        cursor = conn.cursor()
        cursor.execute("SELECT * from equipos")
        resultado = cursor.fetchall()
        
        return resultado
    except psycopg2.Error as e:
        print(f"Error al conectar o consultar la base de datos: {e}")
        return 0
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def obtener_resumen_estados():
    conn = None
    cursor = None
    try:
        conn = psycopg2.connect(host=DB_HOST, port=DB_PORT, database=DB_NAME, user=DB_USER, password=DB_PASS)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT estado, COUNT(*) 
            FROM equipos 
            GROUP BY estado
        """)
        resultados = cursor.fetchall()
        
        # Convertimos los resultados a un diccionario
        resumen = {estado.upper(): cantidad for estado, cantidad in resultados}
        return resumen
    except psycopg2.Error as e:
        print(f"Error al obtener resumen de estados: {e}")
        return {}
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def obtener_equipos_stock():
    conn = None
    cursor = None
    try:
        conn = psycopg2.connect(host=DB_HOST, port=DB_PORT, database=DB_NAME, user=DB_USER, password=DB_PASS)
        cursor = conn.cursor()
        cursor.execute("select count (*) from equipos where estado = 'EN STOCK'")
        resultado = cursor.fetchone()
        return resultado[0] if resultado else 0
    except psycopg2.Error as e:
        print(f"Error al conectar o consultar la base de datos: {e}")
        return 0
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def obtener_equipos_lenovo():
    conn = None
    cursor = None
    try:
        conn = psycopg2.connect(host=DB_HOST, port=DB_PORT, database=DB_NAME, user=DB_USER, password=DB_PASS)
        cursor = conn.cursor()
        cursor.execute("select count (*) from equipos where estado = 'EN STOCK' and marca = 'LENOVO'")
        resultado = cursor.fetchone()
        return resultado[0] if resultado else 0
    except psycopg2.Error as e:
        print(f"Error al conectar o consultar la base de datos: {e}")
        return 0
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def obtener_equipos_apple():
    conn = None
    cursor = None
    try:
        conn = psycopg2.connect(host=DB_HOST, port=DB_PORT, database=DB_NAME, user=DB_USER, password=DB_PASS)
        cursor = conn.cursor()
        cursor.execute("select count (*) from equipos where estado = 'EN STOCK' and marca = 'APPLE'")
        resultado = cursor.fetchone()
        return resultado[0] if resultado else 0
    except psycopg2.Error as e:
        print(f"Error al conectar o consultar la base de datos: {e}")
        return 0
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()



def actualizar_stock(producto, cantidad_a_sumar):
    try:
        conn = psycopg2.connect(host=DB_HOST, port=DB_PORT, database=DB_NAME, user=DB_USER, password=DB_PASS)
        cursor = conn.cursor()
        cursor.execute("UPDATE inventario SET cantidad = cantidad + %s WHERE producto = %s", (cantidad_a_sumar, producto))
        conn.commit()
    except psycopg2.Error as e:
        print(f"Error al actualizar stock: {e}")
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def restar_stock(producto, cantidad_a_restar):
    try:
        conn = psycopg2.connect(host=DB_HOST, port=DB_PORT, database=DB_NAME, user=DB_USER, password=DB_PASS)
        cursor = conn.cursor()
        # Asegúrate de no dejar la cantidad en negativo
        cursor.execute("UPDATE inventario SET cantidad = GREATEST(cantidad - %s, 0) WHERE producto = %s", (cantidad_a_restar, producto))
        conn.commit()
    except psycopg2.Error as e:
        print(f"Error al restar stock: {e}")
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def agregar_elemento(producto, cantidad):
    try:
        conn = psycopg2.connect(host=DB_HOST, port=DB_PORT, database=DB_NAME, user=DB_USER, password=DB_PASS)
        cursor = conn.cursor()
        # Insertar solo si el producto no existe aún
        cursor.execute("SELECT COUNT(*) FROM inventario WHERE producto = %s", (producto,))
        existe = cursor.fetchone()[0]
        if existe == 0:
            cursor.execute("INSERT INTO inventario (producto, cantidad) VALUES (%s, %s)", (producto, cantidad))
            conn.commit()
        else:
            print(f"El producto '{producto}' ya existe en el inventario.")
    except psycopg2.Error as e:
        print(f"Error al agregar elemento: {e}")
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

