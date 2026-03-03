{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "a771189f-2b5c-4f9b-a0ba-362c38daf5da",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      " 5.8\n",
      " 6.8\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "0.8529411764705882\n"
     ]
    }
   ],
   "source": [
    "try:\n",
    "    num1 = float(input())\n",
    "    num2 = float(input())\n",
    "    result = num1 / num2\n",
    "except (ZeroDivisionError, ValueError):\n",
    "    print(\"division by zero or string input occurs\")\n",
    "else:\n",
    "    print(result)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "4baafd25-ae6b-48ef-8bff-122fa803a12c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "YourName 25\n"
     ]
    }
   ],
   "source": [
    "class Person:\n",
    "    def __init__(self, name, age):\n",
    "        self.name = name\n",
    "        self.__age = age\n",
    "\n",
    "    def display(self):\n",
    "        print(self.name, self.__age)\n",
    "\n",
    "p = Person(\"YourName\", 20)\n",
    "p._Person__age = 25\n",
    "p.display()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "a04a45a7-7ef7-440c-b1be-e231baf05d1d",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "YourName 6000\n"
     ]
    }
   ],
   "source": [
    "class Employee:\n",
    "    def __init__(self, name, salary):\n",
    "        self.name = name\n",
    "        self.salary = salary\n",
    "\n",
    "class Manager(Employee):\n",
    "    def add_bonus(self, bonus):\n",
    "        self.salary += bonus\n",
    "\n",
    "    def display(self):\n",
    "        print(self.name, self.salary)\n",
    "\n",
    "m = Manager(\"YourName\", 5000)\n",
    "m.add_bonus(1000)\n",
    "m.display()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 6,
   "id": "88939129-c6cc-4c13-b3ba-77ea6c5eb9d3",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      " 7\n",
      " 7\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "7 7\n"
     ]
    }
   ],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
