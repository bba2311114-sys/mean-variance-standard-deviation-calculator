{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 18,
   "id": "ff88e438-3ae4-4661-bc0e-3c8daa069deb",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "{'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0], 'variance': [[6.0, 6.0, 6.0], [0.6666666666666666, 0.6666666666666666, 0.6666666666666666], 6.666666666666667], 'standard deviation': [[2.449489742783178, 2.449489742783178, 2.449489742783178], [0.816496580927726, 0.816496580927726, 0.816496580927726], 2.581988897471611], 'max': [[6, 7, 8], [2, 5, 8], 8], 'min': [[0, 1, 2], [0, 3, 6], 0], 'sum': [[9, 12, 15], [3, 12, 21], 36]}\n"
     ]
    }
   ],
   "source": [
    "import numpy as np\n",
    "\n",
    "def calculate(lst):\n",
    "    if len(lst) != 9:\n",
    "        raise ValueError(\"List must contain nine numbers.\")\n",
    "\n",
    "    matrix = np.array(lst).reshape(3, 3)\n",
    "\n",
    "    return {\n",
    "        'mean': [\n",
    "            np.mean(matrix, axis=0).tolist(),\n",
    "            np.mean(matrix, axis=1).tolist(),\n",
    "            np.mean(matrix).item()\n",
    "        ],\n",
    "        'variance': [\n",
    "            np.var(matrix, axis=0).tolist(),\n",
    "            np.var(matrix, axis=1).tolist(),\n",
    "            np.var(matrix).item()\n",
    "        ],\n",
    "        'standard deviation': [\n",
    "            np.std(matrix, axis=0).tolist(),\n",
    "            np.std(matrix, axis=1).tolist(),\n",
    "            np.std(matrix).item()\n",
    "        ],\n",
    "        'max': [\n",
    "            np.max(matrix, axis=0).tolist(),\n",
    "            np.max(matrix, axis=1).tolist(),\n",
    "            np.max(matrix).item()\n",
    "        ],\n",
    "        'min': [\n",
    "            np.min(matrix, axis=0).tolist(),\n",
    "            np.min(matrix, axis=1).tolist(),\n",
    "            np.min(matrix).item()\n",
    "        ],\n",
    "        'sum': [\n",
    "            np.sum(matrix, axis=0).tolist(),\n",
    "            np.sum(matrix, axis=1).tolist(),\n",
    "            np.sum(matrix).item()\n",
    "        ]\n",
    "    }\n",
    "\n",
    "print(calculate([0,1,2,3,4,5,6,7,8]))"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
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
   "version": "3.14.6"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
