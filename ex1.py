for i in range(3):
    parola = input('Introdu parola')

    while parola != 'admin':
       print('Error')
       break

    if parola == 'admin':
        print("GRANT ACCESS")
        break
else:
    print("Prea multe incercari! Asteptati o ora!")