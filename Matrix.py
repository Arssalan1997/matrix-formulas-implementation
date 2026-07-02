#Written With Python 3.8#


from copy import deepcopy

CountOfListElementsStr = input("Enter the count of the items(each item as a list) of your list : ")


def integer_identifier__zero_integer_identifier(str_if_integer):  # zero : as the matrix can not have length of '0'
    integer_white_list = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    need_to_reenter_input = 1  # 1 means that the entered input contains non-integer characters.
    while need_to_reenter_input == 1:
        if len(str_if_integer) != 0 and str_if_integer == "0" * len(str_if_integer):
            need_to_reenter_input = 1
            print("\nYou can not have matrix with length '0', Try again : ")
            str_if_integer = input("\nvalue = ")
            continue  # if the input value is '0'|'0...0'  then after re-input force,make the next while step_check
        elif str_if_integer == "":
            need_to_reenter_input = 1
            print("\nYou can not have matrix with no length specified, Try again : ")
            str_if_integer = input("\nvalue = ")
            continue  # if the input value is null, then after re-input force,make the next while step_check
        for s in str_if_integer:
            if s in integer_white_list:
                need_to_reenter_input = 0  # input integers safe,if any chr safe then keeps 0 and gets out next round
            else:
                need_to_reenter_input = 1  # as soon as just one non-integer seen > breaks and gets new value next.
                break
        if need_to_reenter_input == 1:
            print("\nYour entered value is not supported.Try again : ")  # had some non-integer in some index(renewNeed)
            str_if_integer = input("\nvalue = ")
    return str_if_integer


CountOfListElements = int(integer_identifier__zero_integer_identifier(CountOfListElementsStr))


# The function reduces error return to the user by forcing the user to re-input if the user enters non-integer
# value or inputs '0' or inputs '0000'.(The matrix can not have length of '0'), or the user inters null


def float_identifier(str_if_float, item):  # to check whether the matrix values not-float or null
    input_no_float = 1  # until input is not float, the loop continues
    while input_no_float == 1:
        list_str_if_float = list(str_if_float.split("."))  # as there is possibility of float input
        if len(list_str_if_float) == 1 and list_str_if_float[0].isnumeric() == True:  # simplest form
            input_no_float = 0  # to get out of loop if condition met
        elif len(list_str_if_float) == 2:  # 3 possibilities:
            if list_str_if_float[0].isnumeric() == True and list_str_if_float[1].isnumeric() == True:
                input_no_float = 0  # example : 1.2
            elif list_str_if_float[0] == "" and list_str_if_float[1].isnumeric() == True:
                input_no_float = 0  # example : .5
            elif list_str_if_float[0].isnumeric() == True and list_str_if_float[1] == "":
                input_no_float = 0  # example : 5.
        if input_no_float == 1:  # none of upper conditions met : new input forced
            print(f"\nYour entered value({(str(item))!r} value in the last entered item) not supported.Try again : ")
            str_if_float = input("\nvalue = ")
    return str_if_float


print("\nEnter the items of each row (separate them with a ',')")
InputMatrix = list()
for i in range(CountOfListElements):
    i += 1
    TempList = input(f"Item {i} = ").split(",")  # after getting CountOfListElements:gets every list within the list.
    for c in range(len(TempList)):  # calls integer_identifier to reduce error return to the user
        Item = c + 1  # index to item conversion
        TempList[c] = float_identifier(TempList[c], Item)
    InputMatrix.append(TempList)
del TempList
InputMatrixTemp = []
InputMatrix_RowTemp = []
for i in InputMatrix:
    for j in range(len(i)):
        InputMatrix_RowTemp.append(float(i[j]))
    InputMatrixTemp.append(InputMatrix_RowTemp)
    InputMatrix_RowTemp = []
InputMatrix.clear()
InputMatrix = list(InputMatrixTemp)
del InputMatrix_RowTemp
del InputMatrixTemp
# for: makes every item in every item of the list as float
LongestItemLength = len(InputMatrix[0])
for i in range(1, len(InputMatrix)):
    if LongestItemLength < len(InputMatrix[i]):
        LongestItemLength = len(InputMatrix[i])
if LongestItemLength >= len(InputMatrix):  # 2 scenarios to make the matrix square : one of them this line.
    # the = : to be able to add "0" to each item to fit square without needing to append 0-items.
    # for : LongestItemLength:we want to make all lists whithin the big list same-length
    for i in InputMatrix:
        for j in range(LongestItemLength - len(i)):
            i.append(0.0)
    # for : appends "0"s to the end of items that their length is not as large as the longest item
    ZeroItem = []
    for i in range(LongestItemLength):
        ZeroItem.append(0.0)
    for i in range(LongestItemLength - len(InputMatrix)):
        InputMatrix.append(ZeroItem)
# first for : makes a list of "0"s with the length of LongestItemLength
# second for : to have a square matrix:appends ZeroItem to the InputList as much as needed to make the
# matrix a square matrix
else:
    for i in InputMatrix:
        for j in range(len(InputMatrix) - len(i)):
            i.append(0.0)
# for : appends "0"s to the end of items that their length is not as large as the len(InputList)
# why not appending zero-lists in this case(else):just filling the existing items with extra zeros enough
print("\nThe InputMatrix is as follow : ")
for i in InputMatrix:
    print(i)


# prints the matrix(after adding enough "0" to the made items in the list and also appending
# zero lists to make the matrix a square matrix


def sum_of_each_row(matrix):  # calculates sum of each row and appends it to sum_of_each_row_list
    sum_of_each_row_list = [sum(k) for k in matrix]
    print("\nThe list containing the sum of each row of the matrix is as follows : ")  # row-after-row output
    if len(sum_of_each_row_list) == 1:  # to reduce to print twice if there would be only one-value in InputMatrix
        print(sum_of_each_row_list)
    elif len(sum_of_each_row_list) > 1:
        print("[", sum_of_each_row_list[0], sep="")
        for p in range(1, len(sum_of_each_row_list) - 1):
            print("", sum_of_each_row_list[p])  # , > supports "["
        print(" ", sum_of_each_row_list[len(sum_of_each_row_list) - 1], "]", sep="")  # " ",>supports "["
    return sum_of_each_row_list


sum_of_each_row(InputMatrix)


def sum_of_each_column(matrix):  # calculates sum of each column and appends it to sum_of_each_column_list
    sum_of_each_column_list = []
    for x in range(len(matrix[0])):
        sum_of_each_column_list.append(sum([y[x] for y in matrix]))
    print("\nThe list containing the sum of each column of the matrix is as follows : ", sum_of_each_column_list,
          sep="\n")
    return sum_of_each_column_list


sum_of_each_column(InputMatrix)


def original_diameter_of_matrix(matrix):
    original_diameter_list = []
    count = 0
    for k in matrix:  # makes the list of OriginalDiameter of the matrix in a very easy way.
        original_diameter_list.append(k[count])
        count += 1
    print("\nThe OriginalDiameter list of the matrix is as follow : ")  # smart output
    if len(original_diameter_list) == 1:  # the state in which there is only one value in the InputMatrix
        print(original_diameter_list)
    elif len(original_diameter_list) > 1:
        count = 1
        print("[", original_diameter_list[0], sep="")
        for z in range(1, len(original_diameter_list) - 1):
            print(" " * count, original_diameter_list[z])  # ',' > supports '['
            count += 1
        print(" ", " " * count, original_diameter_list[len(original_diameter_list) - 1], "]", sep="")  # " ",>"["
    return original_diameter_list


original_diameter_of_matrix(InputMatrix)


def secondary_diameter_of_matrix(matrix):
    secondary_diameter_list = []
    count = len(matrix[0]) - 1
    for k in matrix:  # makes the list of SecondaryDiameter of the matrix in a very easy way.
        secondary_diameter_list.append(k[count])
        count -= 1
    print("\nThe SecondaryDiameter list of the matrix is as follow : ")  # smart output
    if len(secondary_diameter_list) == 1:  # the state in which there is only one value in the InputMatrix
        print(secondary_diameter_list)
    elif len(secondary_diameter_list) > 1:
        count = len(secondary_diameter_list) - 1  # count=the number of the items to printed except the first one
        print(" ", " " * count, secondary_diameter_list[0], "]", sep="")  # " ",>supports "["
        count -= 1
        for z in range(1, len(secondary_diameter_list) - 1):
            print(" " * count, secondary_diameter_list[z])  # ',' > supports '['
            count -= 1
        print("[", secondary_diameter_list[len(secondary_diameter_list) - 1], sep="")  # " ",>"["
    return secondary_diameter_list


secondary_diameter_of_matrix(InputMatrix)


def transposed(matrix):  # transposed means "taranahade" >>> great use for matrix multiplication
    transposed_matrix = []
    for p in range(len(matrix[0])):  # makes the transposed matrix by changing the row/column index of each value
        temp_list_of_each_column = [k[p] for k in matrix]  # list comprehension
        transposed_matrix.append(temp_list_of_each_column)
        temp_list_of_each_column = []  # gets it cleared for the next column
    del temp_list_of_each_column  # as it is a temp,makes the space free in memory
    return transposed_matrix


Transposed_Matrix = list(transposed(InputMatrix))
print(
    "\nThe transposed matrix of InputMatrix is as follows : ")  # prints the each/by/each column of transposed
for z in Transposed_Matrix:
    print(z)


def multiply(matrix1, matrix2):  # multiply matrix1 * matrix2
    if len(matrix1[0]) == len(matrix2):
        k = 0  # to walk through each element of matrix1 to make a *map
        z = 0  # to walk through each element of matrix2 to make a *map
        sum_of_each_row_in_row = 0  # sum of matrix1 elements * matrix2 elements
        temp_row_of_multiplication_list = []  # temp list that after filled out,appended to the final matrix and cleared
        multiply_matrix = []  # matrix of matrix1 * matrix2
        transposed_matrix2 = list(transposed(matrix2))
        for x in range(len(matrix1)):
            for y in range(len(transposed_matrix2)):
                while k < len(matrix1[x]):  # code: and z < len(transposed_matrix2[y])  > as equal counters > skipped
                    sum_of_each_row_in_row += matrix1[x][k] * transposed_matrix2[y][z]  # value * value
                    k += 1  # to make mapping possible
                    z += 1  # to make mapping possible
                temp_row_of_multiplication_list.append(sum_of_each_row_in_row)  # (row * row) gets in temp
                k = 0  # to make next row/new column *map possible
                z = 0  # to make next row/new column *map possible
                sum_of_each_row_in_row = 0  # after the second row gets finished>sum cleared
            multiply_matrix.append(temp_row_of_multiplication_list)  # any row of first done with all second rows
            temp_row_of_multiplication_list = []  # cleared for the next row of first
        del temp_row_of_multiplication_list
        return multiply_matrix
    else:
        print("\nThe multiplication is impossible(The column count of first matrix not equal \
with the row count of second matrix)!")
        return "operation impossible"  # so the Multiply_Matrix[0][0] is str and no print made


Multiply_Matrix = list(multiply(InputMatrix, InputMatrix))
if type(Multiply_Matrix[0][0]) == float:  # if the operation okay, then there are nested lists with float values
    print("\nThe multiply_matrix of input matrixes is as follows : ")
    for i in Multiply_Matrix:
        print(i)


def sum_of_two_matrix(matrix1, matrix2):
    if len(matrix1) == len(matrix2) and len(matrix1[0]) == len(matrix2[0]):
        sum_matrix = []  # final result
        temp_row_of_sum_matrix = []  # temp matrix for keeping row/row
        sum_of_2elements = 0
        x = 0  # index for every list in m1 that will be incremented one by one for list/list mapping to be possible
        y = 0  # index for every list in m2 that will be incremented one by one for list/list mapping to be possible
        m = 0  # index for every value in lists of m1 to make it possible to mapping value-by-value
        n = 0  # index for every value in lists of m1 to make it possible to mapping value-by-value
        while x < len(matrix1):  # code: and y < len(matrix2):  > as the counts equal : skipped
            while m < len(matrix1[x]):  # code: and n < len(matrix2[y])  > as the counts equal : skipped
                sum_of_2elements = matrix1[x][m] + matrix2[y][n]  # value + value
                temp_row_of_sum_matrix.append(sum_of_2elements)  # then appends to a templist
                m += 1  # to make it possible to map between values of items
                n += 1  # to make it possible to map between values of items
            sum_matrix.append(temp_row_of_sum_matrix)  # the made final row appended to the final
            m = 0  # value index cleared to make mapping possible
            n = 0  # value index cleared to make mapping possible
            temp_row_of_sum_matrix = []  # temp_final_row cleared for the next row/row
            x += 1  # next index available for the mapping to be possible
            y += 1  # next index available for the mapping to be possible
        del temp_row_of_sum_matrix
        return sum_matrix
    else:
        print("\nThe sum is impossible as the two matrixes do not have same dimensions!")
        return "operation impossible"  # so the Multiply_Matrix[0][0] is str and no print made


Sum_Matrix = list(sum_of_two_matrix(InputMatrix, Multiply_Matrix))
if type(Sum_Matrix[0][0]) == float:  # if the operation okay, then there are nested lists with float values
    print("\nThe sum matrix of input matrixes is as follows : ")
    for i in Sum_Matrix:
        print(i)


def sub_matrix_of_determinant(matrix, row_index, column_index):  # based on index argus>makes a matrix out of matrix
    del matrix[row_index]  # removes the row_index row of the matrix
    for k in matrix:
        del k[column_index]  # removes all the items in the column_index column of matrix
    return matrix


def determinant(matrix):
    determinant_value = 0
    if len(matrix) == 1:  # if the matrix has size of 1, there will not be valid determinant value(just the return str)
        determinant_value = "As the length of matrix equals 1, there is no valid determinant value"
    #  the str itself has no use, just a message like a comment to the programmer when checking the code, we will
    # just make use of the fact that the return type in this if is str.
    elif len(matrix) == 2:
        determinant_value = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]  # formula of 2-size square matrix
    elif len(matrix) > 2:
        for x in range(len(matrix[0])):
            matrix_deep_copy = deepcopy(matrix)  # as need to call sub_matrix_of_determinant()(in this function the
            # matrix input changes and returns, so if we send the original version of the matrix to the function
            # ,then it changes...to reduce it,two first-considered options:1-list(),2-copy(),in this case not used as
            # we work with matrix and depth important since the two ones not protect depth(if them used,as soon as
            # depth changed, then the InputMatrix also changed), so the solution:using deepcopy() from copy module
            # as it protects depth>if depth changed of the copied matrix:the original matrix not changed)
            if x % 2 == 0:  # based on the formula:as even indexes (+1) factor and odd indexes (-1) factor
                determinant_value += matrix[0][x] * determinant(sub_matrix_of_determinant(matrix_deep_copy, 0, x))
            # same as else statement:the first row items * the determinant of newly-made matrixes by removing the rows
            # and columns of the keeping-row-column of the current item(matrix[0][x])
            else:
                determinant_value += (-1) * matrix[0][x] * determinant(sub_matrix_of_determinant(matrix_deep_copy, 0, x))

    return determinant_value  # if length of square matrix=1>just str output, else(the length of square matrix even)
# the determinant value calculated returns


InputMatrix_Determinant = determinant(InputMatrix)
print("\nThe determinant of InputMatrix is as follows : ")  # function output
print(InputMatrix_Determinant)


def inverse_matrix(matrix):  # if the InputMatrix square(which forced to be square),and its InputMatrix_Determinant
    # value not equals '0' > then the InputMatrix will have inverse_matrix
    if len(matrix) == 1:
        print("The 1-length matrix can not have inversed matrix format.")  # a message just to display the fact
        matrix_inverse = "operation is impossible"  # no intention of printing just to use the return data type
    elif InputMatrix_Determinant == 0:  # as in order to have the inverse_matrix:the final step:multiplying the
        #  items of "ELHAGHI" matrix by 1/determinant of the matrix we wanted to find its reversed matrix
        print("As the determinant of the matrix equals 0, the matrix has no reverse_matrix_format")  # last line
        matrix_inverse = "operation impossible"  # the return value itself will not be used, just its data type used
    else:
        if len(matrix) == 2:   # the upcoming lines after the elif : just according to the formula when length=2
            matrix_deep_copy = deepcopy(matrix)  # same description (3 times used:this is the second)
            matrix_deep_copy[0][0], matrix_deep_copy[1][1] = matrix_deep_copy[1][1], matrix_deep_copy[0][0]
            matrix_deep_copy[0][1] = -matrix_deep_copy[0][1]
            matrix_deep_copy[1][0] = -matrix_deep_copy[1][0]
            matrix_inverse = list(matrix_deep_copy)
        else:   # meaning the matrix length is >=3
            matrix_inverse = list()  # a currently-null matrix(list) made
            matrix_inverse_row_temp = list()  # temp_list to contain each row of matrix_inverse and then cleared for
            # next
            for a in range(len(matrix)):  # this-and-after for used based on range(len) in order to be able to send
                # indexes as second and third arguments of the sub_matrix_of_determinant() and then get the newly-made
                # matrix determinant and of course append it with a agent_list-in-between to the matrix_inverse
                for b in range(len(matrix[a])):  # refer to the before-for comment
                    matrix_deep_copy = deepcopy(matrix)  # same description (3 times used:this is the third)
                    matrix_inverse_row_temp.append(determinant(sub_matrix_of_determinant(matrix_deep_copy, a, b)))
                    # determinant of the newly-made matrix based on the current walked-to item in matrix appended to the
                    # matrix_inverse_row_temp
                matrix_inverse.append(matrix_inverse_row_temp)   # one-row of walking completed(one list in the matrix),
                # matrix_inverse_row_temp appended to the matrix_inverse
                matrix_inverse_row_temp = []   # cleared for the next row step >>>  UP TO HERE:"KAHAD" MATRIX
                # HAS BEEN MADE.
            del matrix_inverse_row_temp   # space freed as no more use(tempList)
            for d in range(len(matrix_inverse)):   # used to make the "HAMSAZE" matrix of "KAHAD" matrix
                for e in range(len(matrix_inverse[d])):
                    if d % 2 == 0:  # for all even rows of the matrix, we need to have the odd-indexed elements to be
                        if e % 2 == 1:  # multiplied by continuation: (-1) and the even-indexed elements not changed
                            matrix_inverse[d][e] = (-1) * matrix_inverse[d][e]
                    else:  # (d % 2 == 1):the odd lines of the matrix:the even-indexed items need to be multiplied
                        # by (-1)
                        if e % 2 == 0:  # continuation:and the odd-indexed items not changed
                            matrix_inverse[d][e] = (-1) * matrix_inverse[d][e]
            matrix_inverse = transposed(matrix_inverse)  # according to the formula:the "HAMSAZE" matrix needs to be
            # transposed
        for q in matrix_inverse:
            for w in range(len(q)):
                q[w] = (1 / InputMatrix_Determinant) * q[w]  # each item of the "ElHAGHI" matrix multiplied
                # by InputMatrix_Determinant
    return matrix_inverse


print("\nThe inverse_matrix of the InputMatrix is as follows : ")
Inverse_Matrix = list(inverse_matrix(InputMatrix))
if type(Inverse_Matrix[0]) == list:     # if the determinant not '0':matrix returns>so it has lists with elements
    for i in Inverse_Matrix:
        print(i)
input("\n\n\nPress enter to exit the program ")
