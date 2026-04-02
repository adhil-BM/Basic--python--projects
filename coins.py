import random 

class Coin:
    def __init__(self,rare = False,clean = True,heads = True,**kwargs):

        for key, value in kwargs.items():
             setattr(self,key,value)

        self.is_rare = rare
        self.is_clean = clean
        self.heads = heads
    

        if self.is_rare:
            self.value = self.original_value * 1.25
        else:
            self.value = self.original_value

        if self.is_clean:
            self.colour = self.clean_colour
        else:
            self.colour = self.rusty_colour 

    def clean(self):
         self.colour = self.clean_colour
    
    def rust(self):
        self.colour = self.rusty_colour

    def flip(self):
        heads_option = [True,False]
        choice = random.choice(heads_option)
        self.heads = choice

    def __del__(self):
        return ('coin spent!')  

    def __str__(self):
         if self.original_value >= 1.00:
              return f'{int(self.original_value)} Pound Coin'
         else:
              return f'{int(self.original_value * 100)}p Coin'



class One_Pound(Coin):
    def __init__(self):
            data = {
                'original_value' : 1.00,
                'clean_colour' : 'gold',
                'rusty_colour' : 'greenish',
                'diameter' : 22.5,
                'thickness': 3.14,
                'mass' : 9.5
            }
    
            super().__init__(**data)


class One_Pence(Coin):
    def __init__(self):
            data = {
                'original_value' : 0.01,
                'clean_colour' : 'bronce',
                'rusty_colour' : 'brownish',
                'diameter' : 25.9,
                'thickness': 1.85,
                'mass' : 7.12
            }
    
            super().__init__(**data)

class Five_Pence(Coin):
    def __init__(self):
            data = {
                'original_value' : 0.5,
                'clean_colour' : 'silver',
                'rusty_colour' : None,
                'diameter' : 18.0,
                'thickness': 1.77,
                'mass' : 3.25
            }
            super().__init__(**data)

    def rust(self):
         self.colour = self.clean_color

coins = [One_Pence(),Five_Pence(),One_Pound()]

for coin in coins:
     arguments = [coin,coin.colour,coin.value,coin.diameter,coin.thickness,coin.mass]

     string = '{} :  colour: {} ,value: {} ,diameter: {} ,thickness: {} ,mass: {} '.format(*arguments)
     print(string)
