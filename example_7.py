from PIL import Image, ImageDraw

class Shape:
    def __init__(self):
        self.back_color = (155, 213, 117, 100)
        self.im = Image.new('RGBA', (700, 800), self.back_color)
        self.draw1 = ImageDraw.Draw(self.im)

    def draw(self):
        pass

    def erase(self):
        self.im = Image.new('RGBA', (700, 800), self.back_color)
        self.draw1 = ImageDraw.Draw(self.im)

    def save(self):
        print("Backgrpund was created")
        return self.im.save('picture.png', quality=95)
    
class Circle(Shape):
    def draw(self):
        self.draw1.ellipse((215, 510, 515, 700), outline='red', fill='yellow')
        self.draw1.ellipse((225, 520, 505, 690), outline='red', fill=self.back_color)
        

    def erase(self):
        self.draw1.ellipse((75, 100, 175, 200), fill=self.back_color)

    def save(self):
        print("Image with cirle was created")
        return self.im.save('draw-circle.png', quality=95)

class Triahgle(Shape):
    def draw(self):
        self.draw1.polygon([(400, 100), (350, 200), (450, 200)], fill=(255, 255, 255))

    def erase(self):
        self.draw1.polygon([(400, 100), (350, 200), (450, 200)], fill=self.back_color)

    def save(self):
        print("Image with triangle was created")
        return self.im.save('draw-triangle.png', quality=95)
    
class Cone(Shape):
    def draw(self):
        self.draw1.polygon([(365, 100), (215, 605), (515, 605)], fill='yellow')
        self.draw1.polygon([(365, 115), (225, 605), (505, 605)], fill=self.back_color)
        self.draw1.ellipse((215, 510, 515, 700), fill='yellow')
        self.draw1.ellipse((225, 520, 505, 690), fill=self.back_color)

    def erase(self):
        self.draw1.polygon([(365, 100), (215, 605), (515, 605)], fill=self.back_color)
        self.draw1.ellipse((215, 510, 515, 700), fill=self.back_color)

    def save(self):
        print("Image with cone was created")
        return self.im.save('draw-cone.png', quality=95)
    
class Paraboloid(Shape):
    def draw(self):
        for i in range(0, 255, 1): 
            y_1 = 665 - (i ** 2) / 150
            y_2 = (665 + (i * 1.5) / 10) - (i ** 2) / 150
            x_1 = 365 - i 
            x_2 = 365 + i
            color_blue = 0
            color_green = 255 - i
            color_red = 0
            if i == 254:
                self.draw1.ellipse((x_1, y_1, x_2, y_2), outline="black", fill="grey")
            elif not (i % 15):
                self.draw1.ellipse((x_1, y_1, x_2, y_2), outline="black", fill=(color_red, color_green, color_blue))
            else:
                self.draw1.ellipse((x_1, y_1, x_2, y_2), fill=(color_red, color_green, color_blue))
            # print(i, x_1, x_2)
            # print(color_blue)


# https://realpython.com/python-magic-methods/

    # def erase(self):
    #     self.draw1.polygon([(400, 100), (350, 200), (450, 200)], fill=self.back_color)

    def save(self):
        print("Image with paraboloid was created")
        return self.im.save('draw-paraboloid.png', quality=95)


def work_with_obj(obj):
    obj.draw()
    obj.save()

def update_obj(obj):
    obj.erase()
    obj.save()

def menu():
    while True:
        print("\n МЕНЮ:\n\t1- Створити фон.\n\t2- Створити коло.\n\t3- Створити трикутник.\n\t4- Створити конус.\n\t5- Створити параболоід.\n\t6- Вихід з програми.")
        choice = input("Ваш вибір: ")
        match choice:
            case '1':
                s = Shape()
                s.save()
            case '2':
                c = Circle()
                work_with_obj(c)
            case '3':
                t = Triahgle()
                work_with_obj(t)
            case '4':
                cone = Cone()
                work_with_obj(cone)
            case '5':
                p = Paraboloid()
                work_with_obj(p)
            case '6':
                break
            case _:
                print("Зробіть свій вибір уважно!")

if __name__ == '__main__':
    menu()

