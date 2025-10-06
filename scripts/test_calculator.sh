#!/bin/bash

# source is like a import in other languages(javaScript, Java, or Python).
source ./calculator.sh

echo "Running Tests..."
failed=0

# Test addition
# $() is command substitution. The standard output of $() will be assigned to a variable result.
result=$(add 2 3)
if [ "$result" -eq 5 ]; then
    echo "✓ Addition test passed"
else
    echo "✗ Addition test failed"
    failed=1
fi

# Test subtraction
result=$(subtract 10 3)
if [ "$result" -eq 7 ]; then
    echo "✓ Subtraction test passed"
else
    echo "✗ Subtraction test failed"
    failed=1
fi

# Test multiplication
result=$(multiply 4 5)
if [ "$result" -eq 20 ]; then
    echo "✓ Multiplication test passed"
else
    echo "✗ Multiplication test failed"
    failed=1
fi

# Test Division
result=$(divide 15 3)
if [ "$result" -eq 5 ]; then
    echo "✓ Division test passed"
else
    echo "✗ Division test failed"
    failed=1
fi

if [ $failed -eq 0 ]; then
    echo "All tests passed!"
    exit 0
else
    echo "Some tests failed"
    exit 1
fi