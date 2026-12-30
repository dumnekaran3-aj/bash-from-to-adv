#!/bin/bash

declare -a numbers=(10 20 30 40 50)
sum=0

for num in "${numbers[@]}"; do
    sum=$((sum + num))
done

count=${#numbers[@]}
mean=$((sum / count))


echo "Elements: ${numbers[*]}"
echo "Sum: $sum"
echo "Count: $count"
echo "Mean: $mean"
echo ""

declare -A constants
constants[pi_approx]=3
constants[e_approx]=2
constants[golden_ratio_approx]=1

radius=5
area_circle=$((constants[pi_approx] * radius * radius))
circumference=$((2 * constants[pi_approx] * radius))

echo "--- Associative Array (Circle Geometry) ---"
echo "Radius: $radius"
echo "Approx Area: $area_circle"
echo "Approx Circumference: $circumference"
echo ""

declare -A matrix
matrix[0,0]=2
matrix[0,1]=4
matrix[1,0]=6
matrix[1,1]=8

scalar=3
echo "--- Simulated 2D Matrix (Scalar Multiplication by $scalar) ---"
for ((i=0; i<2; i++)); do
    row_output=""
    for ((j=0; j<2; j++)); do
        val=$((matrix[$i,$j] * scalar))
        row_output="$row_output $val"
    done
    echo "$row_output"
done
