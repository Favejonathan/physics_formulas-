                                                                    
a = 'Velocity = displacement / time'
b = 'Force = mass * acceleration'
c = 'Acceleration = velocity / time'
d = 'Workdone = force * distance'
e = 'Pressure = force / area'

print(f'a = {a}')
print(f'b = {b}')
print(f'c = {c}')
print(f'd = {d}')
print(f'e = {e}')

user_choice = input('Which formula would you like to use (a/b/c/d/e): ').lower()
if user_choice == 'a':
    print('Insert the values of displacement and time')
    displacement = float(input('displacement: '))
    time  = float(input('time: '))
    print(f'Velocity is equal to {displacement/time}')   

elif user_choice == 'b':
    print('Insert the values of mass and acceleration')
    mass = float(input('mass (kg): '))
    acceleration = float(input('acceleration (m/s**2): '))
    print(f'Force is equal to {mass * acceleration}N')

elif user_choice == 'c':
    print('Insert the values of velocity and time')
    velocity = float(input('velocity (m/s): '))
    time = float(input('time (s): '))
    print(f'Acceleration is equal to {velocity/time}m/s**2')

elif user_choice == 'd':
    print('Insert the values of force and distance')
    force = float(input('force (N): '))
    distance = float(input('distance (m): '))
    print(f'Workdone is eual to {force/distance}N/m')

elif user_choice == 'e':
    print('Insert the values of force and area')
    force = float(input('force (N): '))
    area = float(input('area (m**2): '))
    print(f'Pressure is equal to {force/area}N/m**2')

elif user_choice not in a or b or c or d or e:
    print('Invalid choice')
