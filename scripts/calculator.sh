#!/bin/bash

# $1 and $2 take positional parameters. $1 is the first input and $2 is the second input. 
# Don't forget to add a space between [ and ] because [ and] are command themselves.
# [ is an alias for test command. 

add(){
    echo $(($1 + $2))
}

subtract(){
    echo $(($1 - $2))
}

multiply(){
    echo $(($1 * $2))
}

divide(){
    if [ $2 -eq 0 ]; then
        echo "Error: division by zero"
        return 1
    fi
    echo $(($1 / $2))
}

if [ "$1" == "test" ]; then
    echo "Running in test mode"
    exit 0
fi

echo "Best Calculator Ever!"
echo "Add 5 + 3 = $(add 5 3)"
echo "Subtract 10 - 4 = $(subtract 10 4)"
echo "Multiply 6 * 7 = $(multiply 6 7)"
echo "Divide 20 / 4 = $(divide 20 4)"