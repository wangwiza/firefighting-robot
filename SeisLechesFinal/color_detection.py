CS22_COLORS = { # The dirty one
    'RED': (232.026, 31.053, 28.921),
    'GREEN': (26.75, 94.183, 44.240),
    'BLUE': (28.657, 38.030, 60.134),
    'WOOD': (250.407, 154.667, 93.759)
}

CS21_COLORS = { # The clean one
    'RED': (183.841, 36.114, 17.568),
    'GREEN': (22.577, 108.859, 27.718),
    'BLUE': (24.008, 45.016, 38.238),
    'WOOD': (188.475, 169.656, 53.623)
}

#computes Eucledian distance of the RGB values
def get_distance(rgb: list, cluster: tuple) -> float:
    return ((rgb[0]-cluster[0])**2+(rgb[1]-cluster[1])**2+(rgb[2]-cluster[2])**2)**0.5

#Identifies the color being read by the color sensors
def identify_color(rgb: list, color_dict: dict) -> str:
    #when the sensor reads none, we treat it as wood 
    if None in rgb:
        return 'WOOD'
    result = min(color_dict.items(), key=lambda c: get_distance(rgb, c[1]))[0]
    if (result == 'GREEN' or result == 'BLUE') and rgb[0] >= 50:
        result = 'WOOD'
    return result

if __name__ == "__main__":
    print(identify_color((1,2,3), CS21_COLORS))