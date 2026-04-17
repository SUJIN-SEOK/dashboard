import pandas as pd
import streamlit as st
df = pd.read_csv('./datasets/CO2_emissions/CO2_emissions.csv')
df

st.title('This is title')
st.header('This is header')
st.subheader('This is subheader')

st.markdown(
    '''
    This is main text.
    This is how to change the color of
    text :red[Red,] :blue[Blue,] :green[Green.]
    This is **Bold** and *Italic* text
    '''
)

st.text(
    '''
    This is main text.
    This is how to change the color of
    text :red[Red,] :blue[Blue,] :green[Green.]
    This is **Bold** and *Italic* text
    '''
)

st.title('Title 1')
st.text('Text body 1')
st.divider()
st.title('Title 2')
st.text('Text body 2')

# Streamlit button 함수
def button_write():
    st.write('button activated')
    
# 첫 번째 버튼 그룹 (key 생략 가능하지만, 명시해 주는 것도 좋습니다)
st.button('Reset', type='primary', key='reset_1')
st.button('activate', on_click=button_write, key='activate_1')

# 두 번째 버튼 그룹 (위와 다른 key 값을 지정해야 합니다!)
st.button('Reset', type='primary', key='reset_2')
if st.button('activate', key='activate_2'):
    st.write('button activated')


# Streamlit checkbox 함수
active = st.checkbox('I agree')

if active:
    st.text('Great!')

def checkbox_write():
    st.write('Great!')
st.checkbox('I agree', on_change=checkbox_write, key='agree_checkbox_1')

# Streamlit toggle 함수
toggle = st.toggle(
    'Turn on the switch!', value=True
)
if toggle:
    st.text('Switch is turned on!')
else:
    st.text('Switch is turned off!')

# Streamlit selectbox 함수
option = st.selectbox(
    label='your selection is',
    options=['Car', 'Airplane', 'Train', 'Ship'],
)
st.text('you selected: {}'.format(option))

option = st.selectbox(
    label='your selection is',
    options=['Car', 'Airplane', 'Train', 'Ship'],
    index=None,
    placeholder='select transportation'
)
st.text('you selected: {}'.format(option))

# streamlit radio 함수
option = st.radio(
    'What is your favorite movie genre',
    ["Comedy", "Drama", "Documentary"],
    captions = ['Laugh out loud', 'Get the popcorn', 'Never stop learning']
)
if option:
    st.text('You Selected {}'.format(option))

# Streamlit multiselect 함수
option = st.multiselect(
    label='your selection is',
    options=['Car', 'Airplane', 'Train', 'Ship'],
    placeholder='select transportation'
)
st.text('you selected: {}'.format(option))

# Streamlit slider 함수
score = st.slider('Your score is...', 0, 100, 1)
st.text('Score: {}'.format(score))

from datetime import time

start_time, end_time = st.slider(
    'Working time is...',
    min_value=time(0), max_value=time(23),
    value=(time(8), time(18)),
    format='HH:mm'
)
st.text('Working time: {}, {}'.format(start_time, end_time))

# Streamlit text_input 함수
string = st.text_input(
    'Movie title',
    placeholder='write down the title of your favorite movie'
)
if string:
    st.text('Your answer is '+string)

string = st.text_input(
    'Movie title',
    placeholder='write down the title of your favorite movie',
    type='password'
)
if string:
    st.text('Your answer is' +string)

# streamlit file_uploader 함수
file = st.file_uploader(
    'Choose a file', type='csv', accept_multiple_files=False  
)
if file is not None:
    df = pd.read_csv(file)
    st.write(df)

# Matplotlib & Seaborn 
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset('tips')

fig, ax = plt.subplots()
sns.histplot(df, x='total_bill', ax=ax, hue='time')

st.pyplot(fig)

# Plotly를 통해 그린 그래프 표현
import plotly.express as px

fig2 = px.box(
    data_frame=df, x='day', y='tip',
    facet_col = 'smoker', facet_row = 'sex',
    width=800, height=800
)
st.plotly_chart(fig2)

# Streamlit 앱에서 원하는 변수를 선택하여 그래프 그리기
x_options = ['day','size']
y_options = ['total_bill','tip']
hue_options = ['smoker','sex']

x_option = st.selectbox(
    'Select X-axis',
    index=None,
    options=x_options
)

y_option = st.selectbox(
    'Select Y-axis',
    index=None,
    options=y_options
)

hue_option = st.selectbox(
    'Select Hue',
    index=None,
    options=hue_options
)

if (x_option != None) & (y_option != None):
    if hue_option != None:
        fig3 = px.box(
            data_frame=df, x=x_option, y=y_option, color=hue_option, width=500
        )
    else:
        fig3 = px.box(
            data_frame=df, x=x_option, y=y_option, width=500
        )
        st.plotly_chart(fig3)

# streamlit 앱에 이미지 생성하기
from PIL import Image
img = Image.open('datasets/images/image1.jpg')
st.image(img, width=300, caption='Image from Unsplash')

# 사이드바 생성하기
st.title('This is main page')
with st.sidebar:
    st.title('This is sidebar')
    side_option = st.multiselect(
    label='your selection is',
    options=['Car', 'Airplane', 'Train',
    'Ship','Bicycle'],
    placeholder='select transportation'
)

# columm 생성하기
img2 = Image.open('datasets/images/image2.jpg')
img3 = Image.open('datasets/images/image3.jpg')

col1, col2 = st.columns(2)

with col1:
    st.header('Lemonade')
    st.image(img2, width=300, caption='Image from Unsplash')
with col2:
    st.header('Cocktail')
    st.image(img3, width=300, caption='Image from Unsplash')

# tab 생성하기
tab1, tab2 = st.tabs(['Table','Graph'])

df = pd.read_csv('datasets/medical_cost/medical_cost.csv')
df = df.query('region == "northwest"')

with tab1:
    st.table(df.head(5))

with tab2:
    fig = px.scatter(
        data_frame=df, x='bmi', y='charges'
    )
    st.plotly_chart(fig)

# expander 생성하기
df = pd.read_csv('datasets/medical_cost/medical_cost.csv')
df = df.query('region == "northwest"')

with st.expander("See datatable"):
    st.table(df.head(5))

# 사용자와 interaction 시 변화하는 데이터 유지하기
i = 0
st.header('Session state example1')

plus_one = st.button(
    label='+1',
)

if plus_one:
    i +=1

st.text('i = {}'.format(i))

# 사용자와 interaction 시 변화하는 데이터 유지하기
st.header('Session state example2')

if 'i' not in st.session_state:
    st.session_state['i'] = 0

plus_one = st.button(
    label='+1',
    key='btn_plus1'
)

if plus_one:
    st.session_state['i'] += 1

st.text('i = {}'.format(st.session_state['i']))

# 캐싱
@st.cache_data
def expensive_computation(a, b):
    st.text('Result: {}'.format(a+b))
result = st.button(
    'Calculate',
    on_click=expensive_computation, args=(3, 4,)
)

# CO2 Emission 데이터셋 활용 웹 대시보드 제작하기
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

def load_dataset(path):
    return pd.read_csv(path)

path = 'datasets/CO2_emissions/CO2_Emissions.csv'
df = load_dataset(path)
df.head().T

# 사이드바 생성 및 필터 설정
makers = df['Vehicle Class'].unique().tolist()

with st.sidebar:
    st.markdown('Filter the data you want to analyze: :tulip:')

    st.multiselect(
        'Select the vehicle class you want to analyze: ',
        makers, default=['TWO-SEATER'],
        key='maker_filter'
    )

    st.slider(
        'Select the engine size (Liter) you want to analyze: ',
        min_value = df['Engine Size(L)'].min(),
        max_value = df['Engine Size(L)'].max(),
        value=(df['Engine Size(L)'].quantile(0.1), df['Engine Size(L)'].quantile(0.95)),
        step=.3,
        key='engine_filter'
    )
df = df.loc[
    (df['Vehicle Class'].isin(st.session_state['maker_filter'])) &
    (df['Engine Size(L)'] < st.session_state['engine_filter'][1]) &
    (df['Engine Size(L)'] > st.session_state['engine_filter'][0])
    ]

# 메인 페이지 구성
st.title(
    'Data Analysis - CO2 Emission '
)
st.write(
    '''
    ello there, this web page is a simple data analysis
    web dashboard created using the Python Streamlit library.
    On this page, you can visualize the distribution of
    some variables or the correlation between variables.
    '''
)
st.divider()

# 그래프 1
st.subheader(
    'Analysis of Engine Sizes'
)
col1, col2 = st.columns(2)
with col1:
    st.write(
        '''
        The box plot of engine sizes by automotive manufacturer. What
types of engine sizes do manufacturers produce the most for each brand?
        '''
    )
with col2:
    fig1 = px.box(
        data_frame=df.sort_values('Engine Size(L)', ascending=False),
        x='Make', y='Engine Size(L)', width=300, height=400, points='all'
    )
    st.plotly_chart(fig1)
st.divider()

# 그래프 2
st.subheader('Analysis of Fuel Consumption')

col3, col4 = st.columns(2)
with col3:
    st.write(
        '''
        The scatter plot graph illustrating fuel efficiency based on engine sizes.
        Which manufacturer might have lower fuel efficiency within the same engine size?
        Which manufacturer might have higher fuel efficiency within the same engine size?
        '''
    )
    st.selectbox(
        'Select Y-axis: ',
        [
            'Fuel Consumption City (L/100 km)',
            'Fuel Consumption Hwy (L/100 km)',
            'Fuel Consumption Comb (L/100 km)'
        ],
        key = 'fig2_yaxis'
    )
with col4:
    fig2 = px.scatter(
        data_frame=df, x='Engine Size(L)', y=st.session_state['fig2_yaxis'],
        width=500, color='Make', trendline='ols', trendline_scope='overall'
    )
    st.plotly_chart(fig2)
st.divider()


