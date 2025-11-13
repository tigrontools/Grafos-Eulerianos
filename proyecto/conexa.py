
edges = [
    (1,2),
    (2,3),
    (3,4),
    (3,41),
    (4,5),
    (5,1),
    (5,51),
    (5,52),
]

def get_adyacent_edges_specific(id,edges):
    adyacent = []
    for edge in edges:
        #print("ID:",id," in:",edge,"==",id in edge)
        if id in edge:
            adyacent.append(edge)

    return adyacent


def degree(vertex,edges):
    degree = 0
    for edge in edges:
        if vertex in edge:
            degree+=1
    
    return degree

def is_disconnected(edges):
    redge = edges[0]
    rvertex = redge[0]
    
    t_map = []
    print(rvertex)

    trayectoria(rvertex, t_map,edges)
    
    print(t_map)

    for edge in edges:
        for v in edge:
            if v not in t_map:
                print(f"V: {v} no está en t_map, por lo tanto la gráfica es disconexa")
                return False
    
    print("G es conexa")
    return True
        

def trayectoria(original_vertex, t,edges):

    aedges = get_adyacent_edges_specific(original_vertex,edges)

    for edge in aedges:
        adyacent_vertex = None 
        
        for vertex in edge:
            if vertex != original_vertex and vertex not in t:
                adyacent_vertex = vertex
                break 

        if adyacent_vertex != None:
            #print('Adyacent vertex:',adyacent_vertex)
            t.append(adyacent_vertex)  
            trayectoria(adyacent_vertex,t,edges)



is_disconnected(edges)
    

