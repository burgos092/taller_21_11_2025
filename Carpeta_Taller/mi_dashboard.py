#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dashboard de Análisis de Ventas - Taller Completado
Curso: Diseño Funcional
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# ============================================================================
# PASO 1: CARGAR LOS DATOS
# ============================================================================
print("=" * 60)
print("PASO 1: CARGANDO DATOS REALES")
print("=" * 60)

try:
    df = pd.read_csv('sales_data_2024.csv')
    
    # IMPORTANTE: Convertir fecha a datetime
    df['Date'] = pd.to_datetime(df['Date'])
    
    print("✅ Datos cargados exitosamente")
    print(f"   Total de registros: {len(df)}")
except FileNotFoundError:
    print("❌ ERROR: No se encuentra el archivo 'sales_data_2024.csv'")
    print("   Asegúrate de que el archivo CSV esté en la misma carpeta.")
    exit()

# ============================================================================
# PASO 2: CONFIGURACIÓN VISUAL (Personalización Nivel Intermedio)
# ============================================================================
# Paleta de colores personalizada
colores_barras = '#2E86AB'  # Azul Acero
colores_pastel = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEEAD']
color_linea = '#C5282F'     # Rojo Institucional
color_top5 = '#FF9F1C'      # Naranja vibrante

# Crear la figura grande
fig = plt.figure(figsize=(16, 10))
fig.suptitle('DASHBOARD EJECUTIVO DE VENTAS 2024', 
             fontsize=20, fontweight='bold', color='#333333')

# ============================================================================
# PASO 3: CREAR LAS 4 GRÁFICAS
# ============================================================================

# --- GRÁFICA 1: Ventas Totales por Producto (Barras) ---
ax1 = plt.subplot(2, 2, 1)
ventas_por_producto = df.groupby('Product')['Sales'].sum()

ax1.bar(ventas_por_producto.index, ventas_por_producto.values, color=colores_barras)
ax1.set_title('Ingresos Totales por Producto', fontsize=12, fontweight='bold')
ax1.set_ylabel('Ventas ($COP)')
ax1.tick_params(axis='x', rotation=45, labelsize=8)
ax1.grid(axis='y', linestyle='--', alpha=0.4)

# --- GRÁFICA 2: Distribución Regional (Pastel) ---
ax2 = plt.subplot(2, 2, 2)
ventas_por_region = df.groupby('Region')['Sales'].sum()

# CORRECCIÓN AQUÍ: Creamos el 'explode' dinámicamente según cuántas regiones existan
cantidad_regiones = len(ventas_por_region)
explode_dinamico = [0] * cantidad_regiones 
explode_dinamico[0] = 0.05  # Separamos solo el primer segmento

ax2.pie(ventas_por_region.values, 
        labels=ventas_por_region.index, 
        colors=colores_pastel,
        autopct='%1.1f%%', 
        startangle=90,
        explode=explode_dinamico)
ax2.set_title('Participación de Ventas por Región', fontsize=12, fontweight='bold')

# --- GRÁFICA 3: Tendencia Temporal (Línea) ---
ax3 = plt.subplot(2, 2, 3)
ventas_diarias = df.groupby('Date')['Sales'].sum()

ax3.plot(ventas_diarias.index, ventas_diarias.values, 
         color=color_linea, linewidth=2, marker='o', markersize=4)
ax3.set_title('Tendencia de Ventas (Ene - Abr 2024)', fontsize=12, fontweight='bold')
ax3.set_xlabel('Fecha')
ax3.set_ylabel('Ventas ($)')
ax3.grid(True, alpha=0.3)
plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45)

# --- GRÁFICA 4: Top 5 Productos (Barras Horizontales) ---
ax4 = plt.subplot(2, 2, 4)
top_5_productos = ventas_por_producto.nlargest(5).sort_values(ascending=True)

ax4.barh(top_5_productos.index, top_5_productos.values, color=color_top5)
ax4.set_title('Top 5 Productos Estrella', fontsize=12, fontweight='bold')
ax4.set_xlabel('Total Vendido ($)')

# Etiquetas de valor en las barras
for i, v in enumerate(top_5_productos.values):
    ax4.text(v, i, f' ${v:,.0f}', va='center', fontsize=8)

# ============================================================================
# PASO 4: GUARDAR Y MOSTRAR
# ============================================================================
plt.tight_layout()
plt.savefig('mi_dashboard_ventas_final.png', dpi=150, bbox_inches='tight')
print(f"\n💾 Dashboard guardado como 'mi_dashboard_ventas_final.png'")
print("🚀 Abriendo ventana de visualización...")
plt.show()