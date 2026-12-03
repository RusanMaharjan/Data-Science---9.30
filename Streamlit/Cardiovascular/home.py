import streamlit as st

def Home():
    st.Page('home.py')
    st.header('Home Page')
    
    
    visual, charts = st.tabs(['Visuals', 'charts'])
    with visual:
        st.subheader('Chart')

pages = {
    "Home": {
        st.Page(Home)
    },
    
    "Models": {
        st.Page('app/logistic.py', title='Logistic'),
        st.Page('app/svm.py', title='SVM')
    }
}


pg = st.navigation(pages=pages, position='top')
pg.run()

