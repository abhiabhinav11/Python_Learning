def circle_area(radius : int)->None:
    area=3.14 * radius **2
    print(f" Area of circle : {area}")

def rectangle_area(lenght : int,Breadth : int) ->None:
    area=lenght*Breadth
    print(f"Area of rectangle : {area}")

def triangle_area(height : int ,base : int)->None:
    area=0.5 *base*height
    print(f"Area of triangle : {area}")


if __name__=="__main__":     # this will only print in main file not in imported file 
    circle_area(45)
    rectangle_area(23,2)
    triangle_area(23,15)

