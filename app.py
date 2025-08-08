import streamlit as st

#streamlit ui
st.title('Power calculator')
st.write('Enter a number to calculate squre ,cube, fifth power')

# get user input

n=st.number_input('Enter a integer' ,value=0 ,step=1)

#calculte result

square = n**2
cube = n**3
fifth = n**5

# display result

st.write(f"The square of {n} is: {square}")
st.write(f"The cube of {n} is {cube}")
st.write(f'The fifth power of {n} is: {fifth}')