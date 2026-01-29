"""
Script de população do banco de dados
Cria dados iniciais incluindo um usuário terapeuta padrão
"""
from sqlalchemy.orm import Session
from config.database import SessionLocal, engine, Base
from app.models import User, Patient, Activity, Result
from app.core.security import get_password_hash
from datetime import datetime, timedelta
import random


def seed_database():
    """Popula banco de dados com dados iniciais"""

    # Criar tabelas
    Base.metadata.create_all(bind=engine)

    db: Session = SessionLocal()

    try:
        # Verificar se terapeuta padrão já existe
        existing_therapist = db.query(User).filter(User.username == "admin").first()

        if not existing_therapist:
            # Criar usuário terapeuta padrão com role = 1
            default_therapist = User(
                username="admin",
                password=get_password_hash("admin123"),
                role=1  # 1 = terapeuta
            )
            db.add(default_therapist)
            db.commit()
            db.refresh(default_therapist)
            print(f"Terapeuta padrão criado: username='admin', password='admin123', role=1")
        else:
            print(f"Terapeuta padrão já existe")

        # Opcional: Criar pacientes de exemplo
        sample_patients_data = [
            {
                "username": "paciente_joao",
                "clinic": "Clinica São Paulo",
                "email": "paciente_joao@example.com",
                "phone": "(11) 99999-1111",
                "gender": "male",
                "dominant_hand": "right",
                "notes": "Paciente com boa adesão ao tratamento.",
                "address": "Rua das Flores, 123 - São Paulo/SP",
                "referral_source": "Dr. Almeida"
            },
            {
                "username": "paciente_maria",
                "clinic": "Clinica Rio",
                "email": "paciente_maria@example.com",
                "phone": "(21) 98888-2222",
                "gender": "female",
                "dominant_hand": "left",
                "notes": "Paciente iniciando nova etapa de reabilitação.",
                "address": "Av. Atlântica, 987 - Rio de Janeiro/RJ",
                "referral_source": "Campanha local"
            },
        ]

        for patient_data in sample_patients_data:
            existing_patient = db.query(Patient).filter(Patient.username == patient_data["username"]).first()
            if not existing_patient:
                patient = Patient(**patient_data)
                db.add(patient)
                print(f"Paciente de exemplo criado: {patient_data['username']}")

        db.commit()
        print("\nBanco de dados populado com sucesso!")

        # Criar atividades de exemplo para os pacientes
        print("\n🎯 Criando atividades de exemplo...")
        patients = db.query(Patient).all()
        therapist = db.query(User).filter(User.role == 1).first()
        
        if not therapist:
            print("⚠️  Nenhum terapeuta encontrado, pulando criação de atividades")
            return
        
        activity_types = [
            "Grip Strength Training",
            "Finger Dexterity",
            "Range of Motion",
            "Pinch Strength",
            "Hand Coordination",
            "Wrist Flexibility",
            "Thumb Opposition"
        ]
        
        grip_types = ["pinch", "power", "lateral", "tripod"]
        statuses = ["completed", "completed", "completed", "in_progress", "pending"]
        
        activities_created = []
        for patient in patients:
            # Criar 3-5 atividades por paciente
            num_activities = random.randint(3, 5)
            for i in range(num_activities):
                activity_type = random.choice(activity_types)
                days_ago = random.randint(1, 30)
                activity_date = datetime.now() - timedelta(days=days_ago)
                
                activity = Activity(
                    patient_id=patient.id,
                    therapist_id=therapist.id,
                    type=activity_type,
                    status=random.choice(statuses),
                    grip=random.choice(grip_types),
                    date=activity_date,
                    source_code=f"// Código PhysioLang para {activity_type}\nstart\ngrip {random.randint(300, 800)}\nend",
                    steps=[
                        {"step": 1, "description": "Aquecimento", "duration": 30, "status": "completed"},
                        {"step": 2, "description": "Exercício principal", "duration": 120, "status": "completed"},
                        {"step": 3, "description": "Relaxamento", "duration": 30, "status": "completed"}
                    ],
                    created_at=activity_date
                )
                db.add(activity)
                activities_created.append(activity)
        
        db.commit()
        print(f"{len(activities_created)} atividades criadas!")
        
        # Criar resultados de execução para as atividades
        print("\nCriando resultados de execução...")
        results_created = 0
        
        strength_levels = ["weak", "moderate", "strong"]
        
        for activity in activities_created:
            # Criar 2-8 resultados por atividade
            num_results = random.randint(2, 8)
            for i in range(num_results):
                # Distribuir resultados nos últimos 30 dias
                days_ago = random.randint(0, 30)
                result_date = datetime.now() - timedelta(days=days_ago)
                
                # Status baseado em probabilidade (mais sucessos)
                status_choice = random.choices(
                    ['success', 'partial', 'failed'],
                    weights=[0.6, 0.3, 0.1]  # 60% success, 30% partial, 10% failed
                )[0]
                
                # Sensor data como string JSON
                import json
                sensor_data_dict = {
                    "thumb": random.randint(200, 900),
                    "index": random.randint(200, 900),
                    "middle": random.randint(200, 900),
                    "ring": random.randint(200, 900),
                    "pinky": random.randint(200, 900)
                }
                
                result = Result(
                    activity_id=activity.id,
                    status=status_choice,
                    strength=random.choice(strength_levels),
                    duration_time=result_date + timedelta(minutes=random.randint(5, 30)),
                    sensor_state=json.dumps(sensor_data_dict),
                    created_at=result_date
                )
                db.add(result)
                results_created += 1
        
        db.commit()
        print(f"✅ {results_created} resultados criados!")
        print("\n🎉 Banco de dados populado com sucesso com dados de dashboard!")

    except Exception as e:
        print(f"Erro ao popular banco de dados: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    print("🌱 Iniciando população do banco de dados...")
    seed_database()
