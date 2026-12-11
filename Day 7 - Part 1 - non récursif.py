fichier = open('input.txt','r')
prog = fichier.readlines()
variables = {}
PC = 0

while prog != []:
    ligne = prog[PC]
    ligne = ligne.split()

    if ligne[1] == "->":
        inputs = True
        input1 = ligne[0]
        if input1[0] >= "0" and input1[0] <= "9":
            input1 = int(input1)
        else:
            if input1 in variables:
                input1 = variables[input1]
            else:
                inputs = False
        if inputs:
            wire = ligne[2]
            variables[wire] = input1
            prog.pop(PC)
        else:
            PC += 1
            
    elif ligne[1] == "AND":
        inputs = True
        input1 = ligne[0]
        if input1[0] >= "0" and input1[0] <= "9":
            input1 = int(input1)
        else:
            if input1 in variables:
                input1 = variables[input1]
            else:
                inputs = False
        input2 = ligne[2]
        if input2[0] >= "0" and input2[0] <= "9":
            input2 = int(input2)
        else:
            if input2 in variables:
                input2 = variables[input2]
            else:
                inputs = False
        if inputs:
            wire = ligne[4]
            variables[wire] = input1 & input2
            prog.pop(PC)
        else:
            PC += 1
            
    elif ligne[1] == "OR":
        inputs = True
        input1 = ligne[0]
        if input1[0] >= "0" and input1[0] <= "9":
            input1 = int(input1)
        else:
            if input1 in variables:
                input1 = variables[input1]
            else:
                inputs = False
        input2 = ligne[2]
        if input2[0] >= "0" and input2[0] <= "9":
            input2 = int(input2)
        else:
            if input2 in variables:
                input2 = variables[input2]
            else:
                inputs = False
        if inputs:
            wire = ligne[4]
            variables[wire] = input1 | input2
            prog.pop(PC)
        else:
            PC += 1

    elif ligne[1] == "LSHIFT":
        inputs = True
        input1 = ligne[0]
        if input1[0] >= "0" and input1[0] <= "9":
            input1 = int(input1)
        else:
            if input1 in variables:
                input1 = variables[input1]
            else:
                inputs = False
        input2 = int(ligne[2])
        if inputs:
            wire = ligne[4]
            variables[wire] = input1 << input2
            prog.pop(PC)
        else:
            PC += 1

    elif ligne[1] == "RSHIFT":
        inputs = True
        input1 = ligne[0]
        if input1[0] >= "0" and input1[0] <= "9":
            input1 = int(input1)
        else:
            if input1 in variables:
                input1 = variables[input1]
            else:
                inputs = False
        input2 = int(ligne[2])
        if inputs:
            wire = ligne[4]
            variables[wire] = input1 >> input2
            prog.pop(PC)
        else:
            PC += 1

    elif ligne[0] == "NOT":
        inputs = True
        input1 = ligne[1]
        if input1[0] >= "0" and input1[0] <= "9":
            input1 = int(input1)
        else:
            if input1 in variables:
                input1 = variables[input1]
            else:
                inputs = False
        if inputs:
            wire = ligne[3]
            variables[wire] = 65536 + ~input1
            prog.pop(PC)
        else:
            PC += 1
    if PC == len(prog):
        PC = 0
    #variables["b"] = 46065
            
print(variables["a"])
