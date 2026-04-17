import streamlit as st
import pandas as pd
import plotly.express as px

# Step 1. 데이터 로딩 최적화 및 업로드 기능 구현

# 캐싱을 적용하여 페이지 리런 시 데이터 로딩 비용 최소화
@st.cache_data
def load_dataset(file_or_path):
    return pd.read_csv(file_or_path)

st.title('데이터 분석 대시보드')
st.markdown('Streamlit 고급 기능을 활용한 동적 데이터 분석 대시보드입니다.')
st.divider()

# 사용자 파일 업로더 구현
file = st.file_uploader('분석할 CSV 파일을 업로드하세요.', type='csv', accept_multiple_files=False)

if file is not None:
    df = load_dataset(file)
    st.success('파일이 성공적으로 업로드되었습니다!')
else:
    # 파일이 없을 경우 실습에서 사용한 기본 데이터(CO2_Emissions.csv) 로드
    default_path = 'datasets/CO2_emissions/CO2_Emissions.csv'
    try:
        df = load_dataset(default_path)
        st.info('업로드된 파일이 없어 기본 데이터(CO2 Emissions)를 로드했습니다.')
    except FileNotFoundError:
        st.error('기본 데이터셋 경로를 찾을 수 없습니다. CSV 파일을 업로드해주세요.')
        st.stop()


# Step 4-1. 인터랙티브 기능 및 상태 관리 (사이드바 버튼)

# 세션 상태를 활용하여 분석 시작 버튼 클릭 여부 유지
if 'analyze_click_count' not in st.session_state:
    st.session_state['analyze_click_count'] = 0

with st.sidebar:
    st.title('제어 패널 ')
    if st.button('데이터 분석 상태 업데이트!', type='primary'):
        st.session_state['analyze_click_count'] += 1
    st.text(f"업데이트 횟수: {st.session_state['analyze_click_count']} 회")
    st.divider()


# Step 2. 사이드바 기반 동적 필터링 시스템 구축 & Step 4-2. 토글
with st.sidebar:
    st.markdown('### Filter the data :tulip:')
    
    # 기본 데이터(CO2)의 컬럼이 존재하는지 확인 후 필터 생성
    if 'Vehicle Class' in df.columns and 'Engine Size(L)' in df.columns:
        classes = df['Vehicle Class'].unique().tolist()
        
        # Multiselect 구현
        selected_classes = st.multiselect(
            'Select the vehicle class: ',
            classes, 
            default=['TWO-SEATER', 'COMPACT'] if len(classes) > 1 else classes,
            key='class_filter'
        )

        # Slider 구현
        engine_min = float(df['Engine Size(L)'].min())
        engine_max = float(df['Engine Size(L)'].max())
        
        selected_engine = st.slider(
            'Select the engine size (L): ',
            min_value=engine_min,
            max_value=engine_max,
            value=(df['Engine Size(L)'].quantile(0.1), df['Engine Size(L)'].quantile(0.9)),
            step=0.3,
            key='engine_filter'
        )
        
        # 필터링 적용
        filtered_df = df.loc[
            (df['Vehicle Class'].isin(selected_classes)) &
            (df['Engine Size(L)'] >= selected_engine[0]) &
            (df['Engine Size(L)'] <= selected_engine[1])
        ]
    else:
        st.warning("이 데이터셋에는 'Vehicle Class' 및 'Engine Size(L)' 컬럼이 없어 필터링이 제한됩니다.")
        filtered_df = df

    st.divider()
    
    # Step 4: Toggle을 사용하여 추세선 표시 여부 제어
    show_trendline = st.toggle('산점도 추세선 표시 켜기', value=False, key='trendline_toggle')
    if show_trendline:
        st.caption("그래프에 회귀 추세선(OLS)이 표시됩니다.")



# Step 3. 고급 레이아웃을 활용한 대시보드 구성 (Tabs, Columns, Expander)
# Tabs 생성
tab1, tab2, tab3 = st.tabs(['데이터 개요', '상세 시각화', '원본 데이터'])

# [Tab 1] 데이터 개요
with tab1:
    st.subheader('데이터 요약 정보')
    
    # Columns를 활용한 나란히 배치
    col1, col2 = st.columns(2)
    with col1:
        st.metric("현재 필터링된 데이터 행(Row) 수", f"{len(filtered_df):,} 건")
    with col2:
        st.metric("데이터 열(Column) 수", f"{len(filtered_df.columns)} 개")
    
    # Expander를 통한 상세 설명 숨김 처리
    with st.expander("대시보드 상세 설명 보기"):
        st.write('''
        - 데이터 개요: 전체 데이터의 볼륨과 요약 정보를 보여줍니다.
        - 상세 시각화: Plotly를 활용하여 엔진 크기, 연료 소비량, 제조사 간의 상관관계를 시각적으로 분석합니다. 좌측 사이드바의 토글을 켜면 회귀선이 추가됩니다.
        - 원본 데이터: 필터링된 결과값의 Raw 데이터를 표 형태로 직접 확인하고 탐색할 수 있습니다.
        ''')

# [Tab 2] 상세 시각화
with tab2:
    st.subheader('인터랙티브 시각화 분석')
    
    col3, col4 = st.columns(2)
    
    with col3:
        st.markdown('**엔진 크기 vs 연료 소비량**')
        if 'Engine Size(L)' in filtered_df.columns and 'Fuel Consumption Comb (L/100 km)' in filtered_df.columns:
            # 토글 상태에 따른 trendline 반영
            trend_option = 'ols' if show_trendline else None
            color_option = 'Make' if 'Make' in filtered_df.columns else None
            
            fig1 = px.scatter(
                data_frame=filtered_df, 
                x='Engine Size(L)', 
                y='Fuel Consumption Comb (L/100 km)',
                color=color_option,
                trendline=trend_option,
                height=400
            )
            st.plotly_chart(fig1, use_container_width=True)
        else:
            st.info("시각화에 필요한 X, Y 컬럼이 존재하지 않습니다.")
            
    with col4:
        st.markdown('차량 클래스별 엔진 크기 분포')
        if 'Vehicle Class' in filtered_df.columns and 'Engine Size(L)' in filtered_df.columns:
            fig2 = px.box(
                data_frame=filtered_df.sort_values('Engine Size(L)', ascending=False),
                x='Vehicle Class', 
                y='Engine Size(L)', 
                color='Vehicle Class',
                points='all',
                height=400
            )
            st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("시각화에 필요한 X, Y 컬럼이 존재하지 않습니다.")

# [Tab 3] 원본 데이터
with tab3:
    st.subheader('Raw Data')
    st.write('필터링된 데이터프레임을 표 형식으로 확인합니다.')
    st.dataframe(filtered_df, use_container_width=True)