# 🧍‍♂️ Sistema de Análise de Postura para Home Office

Sistema de visão computacional em tempo real que analisa a postura do usuário durante o trabalho em home office.

---

## 🎯 Objetivo do Projeto

Muitas pessoas que trabalham sentadas por longos períodos desenvolvem dores e problemas posturais.  
Este projeto utiliza **Inteligência Artificial e Visão Computacional** para:

- Monitorar postura em tempo real
- Detectar inclinação inadequada da coluna e do pescoço

---

## 🧠 Tecnologias Utilizadas

- **Python 3.10+**
- **OpenCV** – Captura e exibição de vídeo
- **MediaPipe Pose** – Detecção corporal e skeleton tracking
- **NumPy** – Cálculo matemático de ângulos

---

## 🧩 Funcionalidades

- ✅ Detecção corporal em tempo real  
- ✅ Skeleton tracking com MediaPipe Pose  
- ✅ Cálculo de ângulos biomecânicos  
- ✅ Análise do pescoço, tronco e simetria dos ombros  
- ✅ Classificação automática da postura  
- ✅ Interface simples e intuitiva  

---

## 🗂️ Estrutura do Projeto
```bash
postura-home-office/
│
├── main.py # Arquivo principal
├── posture_detector.py # Lógica de detecção e análise postural
├── angle_utils.py # Cálculo de ângulos e referências verticais
├── alerts.py # Avaliação da postura
├── requirements.txt # Dependências do projeto
```

---

## 📦 Instalação

### 1️⃣ Pré-requisitos
- Python **3.10 ou superior**
- Webcam funcional

### 2️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

## ▶️ Como Executar

```bash
python main.py
