import matplotlib.pyplot as plt
import networkx as nx

# Crear el grafo
G = nx.Graph()

# Nodo central
G.add_node("Cambio Climático")

# Agregar ramas principales
G.add_edges_from([
    ("Cambio Climático", "Causas"),
    ("Cambio Climático", "Consecuencias"),
    ("Cambio Climático", "Impacto en Biodiversidad y Ecosistemas"),
    ("Cambio Climático", "Impacto Económico y Social"),
    ("Cambio Climático", "Acciones Globales y Políticas"),
    ("Cambio Climático", "Educación y Sensibilización"),
])

# Subnodos para cada rama
G.add_edges_from([
    ("Causas", "Actividades humanas"),
    ("Causas", "Deforestación"),
    ("Causas", "Gases de efecto invernadero"),
    
    ("Consecuencias", "Aumento de temperaturas"),
    ("Consecuencias", "Derretimiento de glaciares"),
    ("Consecuencias", "Fenómenos extremos"),
    
    ("Impacto en Biodiversidad y Ecosistemas", "Pérdida de hábitat"),
    ("Impacto en Biodiversidad y Ecosistemas", "Extinción de especies"),
    ("Impacto en Biodiversidad y Ecosistemas", "Ecosistemas marinos"),
    
    ("Impacto Económico y Social", "Menor productividad agrícola"),
    ("Impacto Económico y Social", "Inseguridad alimentaria"),
    ("Impacto Económico y Social", "Migración forzada"),
    
    ("Acciones Globales y Políticas", "Acuerdo de París"),
    ("Acciones Globales y Políticas", "Reducción de emisiones"),
    ("Acciones Globales y Políticas", "Energías renovables"),
    
    ("Educación y Sensibilización", "Hábitos sostenibles"),
    ("Educación y Sensibilización", "Cambio generacional"),
])

# Definir la posición de los nodos
pos = nx.spring_layout(G, seed=30)  # Genera posiciones estéticamente agradables

# Dibujar el grafo
plt.figure(figsize=(12, 12))
nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=3000, font_size=8, font_weight="bold", edge_color="gray")
plt.title("Mapa Conceptual - Cambio Climático", size=15)
plt.show()
