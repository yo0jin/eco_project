import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="우리 학교 환경 퀘스트",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        .block-container {
            padding: 0.4rem 0.5rem 0 0.5rem !important;
            max-width: 100% !important;
        }
        header[data-testid="stHeader"] { display: none !important; }
        footer { display: none !important; }
    </style>
""", unsafe_allow_html=True)

HTML_CODE = r"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>우리 학교 환경 퀘스트</title>
<link href="https://fonts.googleapis.com/css2?family=Poor+Story&display=swap" rel="stylesheet">
<style>
  @font-face {
    font-family: 'Recipekorea';
    src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2001@1.1/Recipekorea.woff') format('woff');
    font-weight: normal;
    font-style: normal;
  }

  * {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
    font-family: 'Poor Story', cursive, sans-serif;
  }

  body {
    background: #0f172a;
    color: #1e293b;
    min-height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
    overflow-x: hidden;
  }

  /* ===== 로그인 화면 ===== */
  #loginScreen {
    position: fixed;
    inset: 0;
    background: linear-gradient(135deg, #ecfdf5 0%, #e0f2fe 100%);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 200;
  }
  #loginScreen .card {
    background: #ffffff;
    padding: 48px 40px;
    border-radius: 28px;
    box-shadow: 0 20px 50px rgba(15, 23, 42, 0.12);
    max-width: 680px;
    width: 92%;
    text-align: center;
  }
  #loginScreen h1 {
    font-family: 'Recipekorea', sans-serif !important;
    font-size: 46px;
    color: #065f46;
    white-space: nowrap;
    margin-bottom: 12px;
    letter-spacing: -0.5px;
  }
  #loginScreen p.sub {
    font-size: 20px;
    color: #475569;
    margin-bottom: 28px;
  }
  #loginScreen input {
    width: 100%;
    max-width: 460px;
    padding: 15px 18px;
    margin-bottom: 14px;
    border: 2px solid #cbd5e1;
    border-radius: 14px;
    font-size: 20px;
    outline: none;
    transition: border-color 0.2s;
  }
  #loginScreen input:focus { border-color: #10b981; }
  #loginScreen button {
    width: 100%;
    max-width: 460px;
    padding: 16px;
    background: #10b981;
    color: #fff;
    border: none;
    border-radius: 14px;
    font-size: 22px;
    font-weight: bold;
    cursor: pointer;
    margin-top: 6px;
  }
  #loginScreen button:hover { background: #059669; }

  /* ===== 캐릭터 커스터마이징 ===== */
  #customScreen {
    position: fixed;
    inset: 0;
    background: linear-gradient(135deg, #f0fdf4 0%, #dbeafe 100%);
    display: none;
    justify-content: center;
    align-items: center;
    z-index: 190;
  }
  #customScreen .card {
    background: #fff;
    padding: 36px 40px;
    border-radius: 26px;
    box-shadow: 0 20px 50px rgba(15, 23, 42, 0.12);
    max-width: 560px;
    width: 92%;
    text-align: center;
  }
  #customScreen h2 { font-size: 32px; color: #065f46; margin-bottom: 18px; }
  .color-row {
    display: flex;
    justify-content: center;
    gap: 12px;
    margin: 14px 0 22px;
    flex-wrap: wrap;
  }
  .swatch {
    width: 42px;
    height: 42px;
    border-radius: 50%;
    cursor: pointer;
    border: 3px solid transparent;
    transition: transform 0.15s;
  }
  .swatch.active { border-color: #0f172a; transform: scale(1.12); }
  #customScreen .start-btn {
    width: 100%;
    padding: 15px;
    background: #10b981;
    color: #fff;
    border: none;
    border-radius: 14px;
    font-size: 22px;
    cursor: pointer;
  }

  /* ===== 게임 화면 ===== */
  #gameScreen {
    display: none;
    flex-direction: column;
    align-items: center;
    width: 100%;
    max-width: 1380px;
    padding: 12px 16px;
    gap: 12px;
  }

  /* 상단 HUD */
  .hud {
    display: flex;
    align-items: center;
    justify-content: space-between;
    width: 100%;
    gap: 14px;
    flex-wrap: nowrap;
  }
  .hud-panel {
    background: #ffffff;
    border-radius: 18px;
    padding: 12px 20px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.18);
    display: flex;
    align-items: center;
    gap: 12px;
    white-space: nowrap;
  }
  #hudRoom { font-size: 24px; font-weight: bold; color: #065f46; }
  #hudStudent { font-size: 19px; font-weight: bold; color: #334155; }

  .hud-panel-gauge {
    flex: 1;
    justify-content: center;
    gap: 14px;
  }
  .gauge-label { font-size: 21px; font-weight: bold; color: #0f172a; }
  .hp-bar {
    display: flex;
    align-items: center;
    gap: 8px;
  }
  .hp-cell {
    width: 34px;
    height: 34px;
    border-radius: 6px;
    border: 2px solid #cbd5e1;
    background: #f1f5f9;
    transition: all 0.25s ease;
  }
  .hp-cell.filled {
    background: linear-gradient(135deg, #22c55e, #16a34a);
    border-color: #15803d;
    box-shadow: 0 0 10px rgba(34, 197, 94, 0.45);
  }
  #hpText {
    font-size: 21px;
    font-weight: bold;
    color: #16a34a;
    min-width: 58px;
    text-align: right;
  }

  .floor-tabs { display: flex; gap: 8px; }
  .floor-btn {
    padding: 9px 14px;
    border-radius: 12px;
    border: 2px solid #cbd5e1;
    background: #f8fafc;
    color: #334155;
    font-size: 18px;
    cursor: pointer;
    font-weight: bold;
  }
  .floor-btn.active {
    background: #dcfce7;
    border-color: #22c55e;
    color: #065f46;
  }

  /* ===== 맵 컨테이너 ===== */
  #mapWrap {
    position: relative;
    width: 100%;
    height: 620px;
    background: #f8fafc;
    border-radius: 22px;
    border: 4px solid #334155;
    overflow: hidden;
    box-shadow: 0 18px 40px rgba(0,0,0,0.35);
    user-select: none;
  }
  .map-room { position: absolute; inset: 0; display: none; }
  .map-room.active { display: block; }

  .wall {
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 48%;
    border-bottom: 5px solid #475569;
  }
  .floor {
    position: absolute;
    top: 48%; left: 0; right: 0; bottom: 0;
  }

  .door, .obj {
    position: absolute;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    cursor: pointer;
    transition: transform 0.15s;
    text-align: center;
  }
  .door {
    background: #fef3c7;
    border: 4px solid #92400e;
    border-radius: 14px 14px 0 0;
    padding: 12px 18px;
    transform: translate(-50%, 0);
    color: #451a03;
    font-weight: bold;
    font-size: 20px;
    box-shadow: 0 4px 10px rgba(0,0,0,0.12);
  }
  .door:hover { transform: translate(-50%, 0) scale(1.05); }
  .obj:hover { transform: translate(-50%, -50%) scale(1.06); }

  .label-tag {
    background: rgba(255,255,255,0.92);
    border: 2px solid #334155;
    border-radius: 10px;
    padding: 4px 10px;
    font-size: 18px;
    font-weight: bold;
    color: #0f172a;
    margin-top: 6px;
    white-space: nowrap;
  }
  .nav-btn {
    position: absolute;
    background: #1e293b;
    color: #fff;
    border: 3px solid #f8fafc;
    border-radius: 14px;
    padding: 10px 20px;
    font-size: 19px;
    font-weight: bold;
    cursor: pointer;
    transform: translate(-50%, -50%);
    z-index: 15;
    box-shadow: 0 6px 14px rgba(0,0,0,0.25);
  }
  .nav-btn:hover { background: #334155; }

  .q-badge {
    position: absolute;
    top: -12px;
    right: -12px;
    width: 30px;
    height: 30px;
    border-radius: 50%;
    background: #f59e0b;
    color: #fff;
    border: 2px solid #fff;
    font-size: 16px;
    font-weight: bold;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 2px 6px rgba(0,0,0,0.25);
  }
  .q-badge.pending { background: #ec4899; }
  .q-badge.done { background: #16a34a; }

  /* 교실 책상 */
  .desk {
    position: absolute;
    width: 96px;
    height: 44px;
    background: #c28e5c;
    border: 3px solid #78350f;
    border-radius: 8px;
    transform: translate(-50%, -50%);
    pointer-events: none;
  }
  .chair {
    position: absolute;
    width: 54px;
    height: 22px;
    background: #475569;
    border-radius: 6px;
    transform: translate(-50%, -50%);
    pointer-events: none;
  }

  /* 플레이어 */
  #player {
    position: absolute;
    transform: translate(-50%, -85%);
    z-index: 30;
    pointer-events: none;
    transition: left 0.14s linear, top 0.14s linear;
    text-align: center;
  }
  #playerName {
    font-size: 17px;
    font-weight: bold;
    background: rgba(15,23,42,0.8);
    color: #fff;
    padding: 2px 8px;
    border-radius: 8px;
    margin-bottom: 2px;
    display: inline-block;
  }

  /* ===== 퀘스트 모달 ===== */
  .modal-backdrop {
    position: fixed;
    inset: 0;
    background: rgba(15, 23, 42, 0.55);
    display: none;
    justify-content: center;
    align-items: center;
    z-index: 100;
  }
  .modal-backdrop.open { display: flex; }
  .modal {
    background: #ffffff;
    border-radius: 24px;
    padding: 30px 32px;
    width: 92%;
    max-width: 500px;
    box-shadow: 0 20px 50px rgba(0,0,0,0.3);
    text-align: center;
  }
  .modal h3 { font-size: 28px; color: #0f172a; margin-bottom: 10px; }
  .modal p { font-size: 20px; color: #475569; margin-bottom: 18px; line-height: 1.45; }
  .upload-box {
    border: 2px dashed #f472b6;
    background: #fdf2f8;
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 18px;
  }
  .upload-box input[type="file"] { font-size: 17px; max-width: 100%; }
  #pendingBanner {
    display: none;
    background: #fce7f3;
    border: 2px solid #ec4899;
    color: #9d174d;
    border-radius: 12px;
    padding: 12px;
    font-size: 20px;
    font-weight: bold;
    margin-bottom: 16px;
  }
  .modal-btns { display: flex; gap: 12px; justify-content: center; }
  .btn-pink {
    flex: 1;
    padding: 14px;
    border: none;
    border-radius: 14px;
    background: #ec4899;
    color: #fff;
    font-size: 21px;
    font-weight: bold;
    cursor: pointer;
  }
  .btn-pink:hover { background: #db2777; }
  .btn-light-pink {
    flex: 1;
    padding: 14px;
    border: 2px solid #f9a8d4;
    border-radius: 14px;
    background: #fce7f3;
    color: #9d174d;
    font-size: 21px;
    font-weight: bold;
    cursor: pointer;
  }
  .btn-light-pink:hover { background: #fbcfe8; }

  #toast {
    position: fixed;
    bottom: 26px;
    left: 50%;
    transform: translateX(-50%);
    background: #0f172a;
    color: #fff;
    padding: 14px 26px;
    border-radius: 16px;
    font-size: 20px;
    font-weight: bold;
    z-index: 300;
    display: none;
    box-shadow: 0 10px 25px rgba(0,0,0,0.3);
  }
</style>
</head>
<body>

<!-- ===== 로그인 화면 ===== -->
<div id="loginScreen">
  <div class="card">
    <h1>🌱 우리 학교 환경 퀘스트</h1>
    <p class="sub">학번과 이름을 입력하고 학교를 탐험해요!</p>
    <input type="text" id="inputSid" placeholder="학번 (예: 30215)" />
    <input type="text" id="inputName" placeholder="이름 (예: 김민수)" />
    <button onclick="goToCustomize()">로그인하고 캐릭터 꾸미기 →</button>
  </div>
</div>

<!-- ===== 캐릭터 커스터마이징 화면 ===== -->
<div id="customScreen">
  <div class="card">
    <h2>캐릭터 옷 색깔을 골라주세요</h2>
    <div id="previewChar" style="margin: 16px auto;"></div>
    <div class="color-row" id="swatchRow"></div>
    <button class="start-btn" onclick="startGame()">학교 탐험 시작하기 →</button>
  </div>
</div>

<!-- ===== 게임 화면 ===== -->
<div id="gameScreen">
  <div class="hud">
    <div class="hud-panel">
      <span id="hudRoom">📌 3층 복도</span>
      <span id="hudStudent"></span>
    </div>
    <div class="hud-panel hud-panel-gauge">
      <span class="gauge-label">환경 게이지</span>
      <div class="hp-bar" id="hpBar">
        <div class="hp-cell"></div><div class="hp-cell"></div><div class="hp-cell"></div><div class="hp-cell"></div><div class="hp-cell"></div>
        <div class="hp-cell"></div><div class="hp-cell"></div><div class="hp-cell"></div><div class="hp-cell"></div><div class="hp-cell"></div>
      </div>
      <span id="hpText">0 / 10</span>
    </div>
    <div class="hud-panel floor-tabs">
      <button class="floor-btn active" id="tab-3f" onclick="goMap('hall3')">3F 교실 · 화장실</button>
      <button class="floor-btn" id="tab-2f" onclick="goMap('hall2')">2F 교무실 · 정수기</button>
      <button class="floor-btn" id="tab-1f" onclick="goMap('hall1')">1F 급식실 · 매점 · 운동장</button>
    </div>
  </div>

  <div id="mapWrap" onclick="walkToClick(event)">
    <!-- 3층 복도 -->
    <div class="map-room active" id="map-hall3">
      <div class="wall" style="background:#fef9c3;"></div>
      <div class="floor" style="background:#e2e8f0;"></div>
      <div class="door" style="left:28%; bottom:52%; width:150px; height:150px;" onclick="event.stopPropagation(); goMap('class3');">🚪<br/>3-2 교실</div>
      <div class="door" style="left:50%; bottom:52%; width:150px; height:150px;" onclick="event.stopPropagation(); goMap('toilet3');">🚻<br/>화장실</div>
      <div class="door" style="left:72%; bottom:52%; width:150px; height:150px;" onclick="event.stopPropagation(); goMap('hall2');">🪜<br/>2층 계단</div>
    </div>

    <!-- 3-2 교실 -->
    <div class="map-room" id="map-class3">
      <div class="wall" style="background:#f8fafc;">
        <div style="position:absolute; left:50%; top:22%; transform:translateX(-50%); width:52%; height:140px; background:#065f46; border:8px solid #78350f; border-radius:10px; display:flex; align-items:center; justify-content:center; color:#fff; font-size:28px; font-weight:bold;">
          깨끗한 교실 만들기
        </div>
      </div>
      <div class="floor" style="background:#d6b082;"></div>

      <!-- 책상/의자 -->
      <div class="desk" style="left:36%; top:62%;"></div><div class="chair" style="left:36%; top:67%;"></div>
      <div class="desk" style="left:64%; top:62%;"></div><div class="chair" style="left:64%; top:67%;"></div>
      <div class="desk" style="left:36%; top:78%;"></div><div class="chair" style="left:36%; top:83%;"></div>
      <div class="desk" style="left:64%; top:78%;"></div><div class="chair" style="left:64%; top:83%;"></div>

      <!-- 분리수거함 -->
      <div class="obj" style="left:15%; top:64%; transform:translate(-50%,-50%);" onclick="event.stopPropagation(); openQuest('recycle', '분리수거 실천하기', '플라스틱, 캔/병, 종이, 일반 쓰레기를 알맞게 분리배출한 사진을 올려주세요.');">
        <div style="display:flex; gap:6px;">
          <div style="width:46px; height:60px; background:#2563eb; color:#fff; border-radius:8px; display:flex; align-items:center; justify-content:center; font-size:15px; font-weight:bold;">플라</div>
          <div style="width:46px; height:60px; background:#ca8a04; color:#fff; border-radius:8px; display:flex; align-items:center; justify-content:center; font-size:15px; font-weight:bold;">캔/병</div>
          <div style="width:46px; height:60px; background:#16a34a; color:#fff; border-radius:8px; display:flex; align-items:center; justify-content:center; font-size:15px; font-weight:bold;">종이</div>
          <div style="width:46px; height:60px; background:#475569; color:#fff; border-radius:8px; display:flex; align-items:center; justify-content:center; font-size:15px; font-weight:bold;">일반</div>
        </div>
        <div class="label-tag">분리수거함</div>
        <div class="q-badge" id="badge-recycle">1</div>
      </div>

      <!-- 이면지함 -->
      <div class="obj" style="left:85%; top:64%; transform:translate(-50%,-50%);" onclick="event.stopPropagation(); openQuest('paper', '이면지 활용하기', '이면지함에 깨끗한 이면지를 모아둔 사진을 올려주세요.');">
        <div style="width:88px; height:62px; background:#92400e; border-radius:10px; display:flex; align-items:center; justify-content:center;">
          <div style="width:62px; height:38px; background:#fefce8; border-radius:4px;"></div>
        </div>
        <div class="label-tag">이면지함</div>
        <div class="q-badge" id="badge-paper">2</div>
      </div>

      <button class="nav-btn" style="left:50%; bottom:4%;" onclick="event.stopPropagation(); goMap('hall3');">🚪 3층 복도로 나가기</button>
    </div>

    <!-- 화장실 -->
    <div class="map-room" id="map-toilet3">
      <div class="wall" style="background:#e0f2fe;"></div>
      <div class="floor" style="background:#f1f5f9;"></div>
      <div class="obj" style="left:32%; top:64%; transform:translate(-50%,-50%);" onclick="event.stopPropagation(); openQuest('handwash', '손 씻을 때 물 아끼기', '손수건을 사용하거나 수도꼭지를 잠근 사진을 올려주세요.');">
        <div style="font-size:56px;">🚰</div>
        <div class="label-tag">세면대 · 물 절약</div>
        <div class="q-badge" id="badge-handwash">3</div>
      </div>
      <div class="obj" style="left:68%; top:64%; transform:translate(-50%,-50%);" onclick="event.stopPropagation(); openQuest('towel', '개인 손수건 사용하기', '종이타월 대신 개인 손수건을 사용한 사진을 올려주세요.');">
        <div style="font-size:56px;">🧻</div>
        <div class="label-tag">손수건 걸이</div>
        <div class="q-badge" id="badge-towel">4</div>
      </div>
      <button class="nav-btn" style="left:50%; bottom:4%;" onclick="event.stopPropagation(); goMap('hall3');">🚪 3층 복도로 나가기</button>
    </div>

    <!-- 2층 복도 -->
    <div class="map-room" id="map-hall2">
      <div class="wall" style="background:#dcfce7;"></div>
      <div class="floor" style="background:#e2e8f0;"></div>
      <div class="door" style="left:25%; bottom:52%; width:145px; height:150px;" onclick="event.stopPropagation(); goMap('office2');">🧑‍🏫<br/>교무실</div>
      <div class="door" style="left:50%; bottom:52%; width:145px; height:150px;" onclick="event.stopPropagation(); goMap('hall1');">🪜<br/>1층 계단</div>
      <div class="obj" style="left:75%; top:35%; transform:translate(-50%,0);" onclick="event.stopPropagation(); openQuest('tumbler', '텀블러 사용하기', '정수기에서 일회용 컵 대신 텀블러를 사용한 사진을 올려주세요.');">
        <div style="font-size:64px;">🥤</div>
        <div class="label-tag">정수기 · 텀블러</div>
        <div class="q-badge" id="badge-tumbler">5</div>
      </div>
    </div>

    <!-- 교무실 -->
    <div class="map-room" id="map-office2">
      <div class="wall" style="background:#f1f5f9;"></div>
      <div class="floor" style="background:#cbd5e1;"></div>
      <div class="obj" style="left:50%; top:58%; transform:translate(-50%,-50%);" onclick="event.stopPropagation(); showToast('선생님: 인증 사진을 올리면 확인 후 수락해 줄게요! 🌱');">
        <svg width="96" height="120" viewBox="0 0 80 100">
          <circle cx="40" cy="24" r="18" fill="#1e293b"/>
          <circle cx="40" cy="27" r="14" fill="#fde68a"/>
          <circle cx="35" cy="26" r="2" fill="#0f172a"/>
          <circle cx="45" cy="26" r="2" fill="#0f172a"/>
          <path d="M35 33 Q40 37 45 33" stroke="#0f172a" stroke-width="2" fill="none"/>
          <rect x="20" y="42" width="40" height="42" rx="10" fill="#2563eb"/>
          <rect x="26" y="82" width="10" height="16" rx="4" fill="#1e293b"/>
          <rect x="44" y="82" width="10" height="16" rx="4" fill="#1e293b"/>
        </svg>
        <div class="label-tag" style="font-size:20px;">담임 선생님</div>
      </div>
      <button class="nav-btn" style="left:50%; bottom:4%;" onclick="event.stopPropagation(); goMap('hall2');">🚪 2층 복도로 나가기</button>
    </div>

    <!-- 1층 복도 -->
    <div class="map-room" id="map-hall1">
      <div class="wall" style="background:#fce7f3;"></div>
      <div class="floor" style="background:#e2e8f0;"></div>
      <div class="door" style="left:25%; bottom:52%; width:145px; height:150px;" onclick="event.stopPropagation(); goMap('cafe1');">🍱<br/>급식실</div>
      <div class="door" style="left:50%; bottom:52%; width:145px; height:150px;" onclick="event.stopPropagation(); goMap('store1');">🏪<br/>매점</div>
      <div class="door" style="left:75%; bottom:52%; width:145px; height:150px;" onclick="event.stopPropagation(); goMap('playground');">🌳<br/>운동장</div>
    </div>

    <!-- 급식실 -->
    <div class="map-room" id="map-cafe1">
      <div class="wall" style="background:#fef3c7;"></div>
      <div class="floor" style="background:#fde68a;"></div>
      <div class="obj" style="left:50%; top:62%; transform:translate(-50%,-50%);" onclick="event.stopPropagation(); openQuest('food', '잔반 없이 먹기', '급식을 남기지 않고 깨끗하게 먹은 식판 사진을 올려주세요.');">
        <div style="font-size:64px;">🍽️</div>
        <div class="label-tag">배식대 · 잔반 제로</div>
        <div class="q-badge" id="badge-food">6</div>
      </div>
      <button class="nav-btn" style="left:50%; bottom:4%;" onclick="event.stopPropagation(); goMap('hall1');">🚪 1층 복도로 나가기</button>
    </div>

    <!-- 매점 -->
    <div class="map-room" id="map-store1">
      <div class="wall" style="background:#ede9fe;"></div>
      <div class="floor" style="background:#e2e8f0;"></div>
      <div class="obj" style="left:50%; top:62%; transform:translate(-50%,-50%);" onclick="event.stopPropagation(); openQuest('ecobag', '장바구니 사용하기', '매점에서 일회용 봉투 대신 장바구니를 사용한 사진을 올려주세요.');">
        <div style="font-size:64px;">🛍️</div>
        <div class="label-tag">매점 · 에코백</div>
        <div class="q-badge" id="badge-ecobag">7</div>
      </div>
      <button class="nav-btn" style="left:50%; bottom:4%;" onclick="event.stopPropagation(); goMap('hall1');">🚪 1층 복도로 나가기</button>
    </div>

    <!-- 운동장 -->
    <div class="map-room" id="map-playground">
      <div class="wall" style="background:linear-gradient(180deg, #bae6fd, #e0f2fe);"></div>
      <div class="floor" style="background:#86efac;"></div>
      <button class="nav-btn" style="left:50%; top:42%;" onclick="event.stopPropagation(); goMap('hall1');">🚪 1층 복도로 들어가기</button>
      <div class="obj" style="left:50%; top:72%; transform:translate(-50%,-50%);" onclick="event.stopPropagation(); openQuest('plogging', '운동장 쓰레기 줍기', '운동장 주변 쓰레기를 주워 분리수거한 사진을 올려주세요.');">
        <div style="font-size:60px;">🧹</div>
        <div class="label-tag">플로깅 · 쓰레기 줍기</div>
        <div class="q-badge" id="badge-plogging">8</div>
      </div>
    </div>

    <!-- 플레이어 캐릭터 -->
    <div id="player" style="left:50%; top:78%;">
      <div id="playerName">학생</div>
      <div id="playerSvg"></div>
    </div>
  </div>
</div>

<!-- ===== 퀘스트 모달 ===== -->
<div class="modal-backdrop" id="questModal">
  <div class="modal">
    <h3 id="qTitle">퀘스트 제목</h3>
    <p id="qDesc">퀘스트 설명</p>
    <div id="pendingBanner">⏳ 선생님의 수락을 기다리는 중입니다</div>
    <div class="upload-box">
      <input type="file" id="qFile" accept="image/*" />
    </div>
    <div class="modal-btns">
      <button class="btn-pink" onclick="verifyQuest()">인증하기</button>
      <button class="btn-light-pink" onclick="closeQuestModal()">닫기</button>
    </div>
  </div>
</div>

<div id="toast"></div>

<script>
  const COLORS = ['#3b82f6', '#ec4899', '#10b981', '#f59e0b', '#8b5cf6', '#ef4444'];
  const ROOM_NAMES = {
    hall3: '📌 3층 복도', class3: '📌 3-2 교실', toilet3: '📌 화장실',
    hall2: '📌 2층 복도', office2: '📌 교무실',
    hall1: '📌 1층 복도', cafe1: '📌 급식실', store1: '📌 매점', playground: '📌 운동장'
  };

  let state = {
    sid: '', name: '', color: COLORS[0],
    room: 'hall3', x: 50, y: 78,
    currentQuestId: null,
    pending: {}, done: {}
  };

  function makeCharSvg(color, scale = 1) {
    const w = 60 * scale, h = 76 * scale;
    return `<svg width="${w}" height="${h}" viewBox="0 0 60 76">
      <circle cx="30" cy="18" r="14" fill="#1e293b"/>
      <circle cx="30" cy="21" r="11" fill="#fde68a"/>
      <circle cx="26" cy="20" r="1.8" fill="#0f172a"/>
      <circle cx="34" cy="20" r="1.8" fill="#0f172a"/>
      <path d="M26 26 Q30 29 34 26" stroke="#0f172a" stroke-width="1.8" fill="none"/>
      <rect x="15" y="33" width="30" height="29" rx="8" fill="${color}"/>
      <rect x="19" y="61" width="8" height="12" rx="3" fill="#1e293b"/>
      <rect x="33" y="61" width="8" height="12" rx="3" fill="#1e293b"/>
    </svg>`;
  }

  function initCustomizer() {
    const row = document.getElementById('swatchRow');
    row.innerHTML = '';
    COLORS.forEach(c => {
      const d = document.createElement('div');
      d.className = 'swatch' + (c === state.color ? ' active' : '');
      d.style.background = c;
      d.onclick = () => {
        state.color = c;
        document.querySelectorAll('.swatch').forEach(s => s.classList.remove('active'));
        d.classList.add('active');
        document.getElementById('previewChar').innerHTML = makeCharSvg(c, 1.6);
      };
      row.appendChild(d);
    });
    document.getElementById('previewChar').innerHTML = makeCharSvg(state.color, 1.6);
  }

  window.goToCustomize = function() {
    const sid = document.getElementById('inputSid').value.trim();
    const name = document.getElementById('inputName').value.trim();
    if (!sid || !name) { alert('학번과 이름을 모두 입력해 주세요!'); return; }
    state.sid = sid; state.name = name;
    document.getElementById('loginScreen').style.display = 'none';
    document.getElementById('customScreen').style.display = 'flex';
    initCustomizer();
  };

  window.startGame = function() {
    document.getElementById('customScreen').style.display = 'none';
    document.getElementById('gameScreen').style.display = 'flex';
    document.getElementById('hudStudent').textContent = `${state.sid} ${state.name}`;
    document.getElementById('playerName').textContent = state.name;
    document.getElementById('playerSvg').innerHTML = makeCharSvg(state.color, 1.15);
    updateHp();
    updatePlayerPos();
  };

  window.goMap = function(roomId) {
    state.room = roomId;
    document.querySelectorAll('.map-room').forEach(r => r.classList.remove('active'));
    document.getElementById('map-' + roomId).classList.add('active');
    document.getElementById('hudRoom').textContent = ROOM_NAMES[roomId] || roomId;

    document.querySelectorAll('.floor-btn').forEach(b => b.classList.remove('active'));
    if (['hall3','class3','toilet3'].includes(roomId)) document.getElementById('tab-3f').classList.add('active');
    else if (['hall2','office2'].includes(roomId)) document.getElementById('tab-2f').classList.add('active');
    else document.getElementById('tab-1f').classList.add('active');

    state.x = 50; state.y = 78;
    updatePlayerPos();
  };

  function clamp(v, min, max) { return Math.max(min, Math.min(max, v)); }

  function updatePlayerPos() {
    state.x = clamp(state.x, 4, 96);
    state.y = clamp(state.y, 52, 93);
    const p = document.getElementById('player');
    p.style.left = state.x + '%';
    p.style.top = state.y + '%';
  }

  window.walkToClick = function(e) {
    const rect = document.getElementById('mapWrap').getBoundingClientRect();
    state.x = ((e.clientX - rect.left) / rect.width) * 100;
    state.y = ((e.clientY - rect.top) / rect.height) * 100;
    updatePlayerPos();
  };

  document.addEventListener('keydown', (e) => {
    if (document.getElementById('gameScreen').style.display !== 'flex') return;
    if (document.getElementById('questModal').classList.contains('open')) return;
    const step = 3.2;
    if (e.key === 'ArrowLeft' || e.key === 'a' || e.key === 'A') state.x -= step;
    if (e.key === 'ArrowRight' || e.key === 'd' || e.key === 'D') state.x += step;
    if (e.key === 'ArrowUp' || e.key === 'w' || e.key === 'W') state.y -= step;
    if (e.key === 'ArrowDown' || e.key === 's' || e.key === 'S') state.y += step;
    updatePlayerPos();
  });

  window.openQuest = function(id, title, desc) {
    state.currentQuestId = id;
    document.getElementById('qTitle').textContent = title;
    document.getElementById('qDesc').textContent = desc;
    document.getElementById('qFile').value = '';
    document.getElementById('pendingBanner').style.display = state.pending[id] ? 'block' : 'none';
    document.getElementById('questModal').classList.add('open');
  };

  window.closeQuestModal = function() {
    document.getElementById('questModal').classList.remove('open');
  };

  window.verifyQuest = function() {
    const fileInput = document.getElementById('qFile');
    if (!fileInput.files || fileInput.files.length === 0) {
      showToast('인증 사진을 먼저 올려주세요!');
      return;
    }
    const qid = state.currentQuestId;
    state.pending[qid] = true;
    document.getElementById('pendingBanner').style.display = 'block';
    const badge = document.getElementById('badge-' + qid);
    if (badge) { badge.className = 'q-badge pending'; badge.textContent = '⏳'; }
    showToast('선생님의 수락을 기다리는 중입니다');
  };

  function updateHp() {
    const count = Object.keys(state.done).length;
    const cells = document.querySelectorAll('#hpBar .hp-cell');
    cells.forEach((cell, i) => cell.classList.toggle('filled', i < count));
    document.getElementById('hpText').textContent = `${count} / 10`;
  }

  let toastTimer = null;
  function showToast(msg) {
    const t = document.getElementById('toast');
    t.textContent = msg;
    t.style.display = 'block';
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { t.style.display = 'none'; }, 2800);
  }
</script>
</body>
</html>
"""

components.html(HTML_CODE, height=820, scrolling=False)
