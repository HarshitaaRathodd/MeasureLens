def calculate_height(a4_pixel_height, object_pixel_height):
    if a4_pixel_height == 0:
        return 0

    pixels_per_cm = a4_pixel_height / 29.7
    object_height_cm = object_pixel_height / pixels_per_cm

    return round(object_height_cm, 2)
