'use client';

import { useAtom } from 'jotai';
import { useCallback, useState } from 'react';
import { gattServerAtom } from '@/store/deviceConnection';

const SENSOR_SERVICE_UUID = '19b10000-e8f0-537e-4f6c-d104768a1211';
const SENSOR_CHARACTERISTIC_UUID = '19b10001-e8f0-537e-4f6c-d104768a1211';

export interface SensorReading {
  thumb: number;
  index: number;
  middle: number;
  ring: number;
  pinky: number;
  palm: number;
}

export interface UseSensorDataOptions {
  gattServer?: any;
}

// Debug flag - set to true to enable verbose logging
const DEBUG_SENSOR = false;

export function useSensorData(options?: UseSensorDataOptions) {
  const [gattServerFromAtom] = useAtom(gattServerAtom);
  const gattServer = options?.gattServer || gattServerFromAtom;
  const [sensorCharacteristic, setSensorCharacteristic] = useState<any>(null);

  if (DEBUG_SENSOR) {
    console.log('🔧 useSensorData inicializado:', {
      gattServerFromOptions: !!options?.gattServer,
      gattServerFromAtom: !!gattServerFromAtom,
      gattServerFinal: !!gattServer,
      connected: gattServer?.connected
    });
  }

  const connectToService = useCallback(async () => {
    if (DEBUG_SENSOR) {
      console.log('🔍 Verificando gattServer:', !!gattServer, 'conectado:', gattServer?.connected);
    }

    if (!gattServer?.connected) {
      throw new Error('Dispositivo não está conectado');
    }

    try {
      if (DEBUG_SENSOR) console.log('🔌 Conectando ao serviço de sensores...');

      const service = await gattServer.getPrimaryService(SENSOR_SERVICE_UUID);
      if (DEBUG_SENSOR) console.log('✅ Serviço de sensores encontrado');

      const characteristic = await service.getCharacteristic(SENSOR_CHARACTERISTIC_UUID);
      if (DEBUG_SENSOR) console.log('✅ Característica de sensores encontrada');

      setSensorCharacteristic(characteristic);
      return characteristic;
    } catch (error) {
      console.error('❌ Erro ao conectar ao serviço:', error);
      throw error;
    }
  }, [gattServer]);

  const readSensorData = useCallback(async (): Promise<SensorReading | null> => {
    if (!sensorCharacteristic) {
      try {
        await connectToService();
      } catch (error) {
        console.error('Erro ao conectar ao serviço:', error);
        return null;
      }
    }

    try {
      const dataView = await sensorCharacteristic.readValue();
      const data = new Uint8Array(dataView.buffer);
      
      return parseSensorData(data);
    } catch (error) {
      console.error('Erro ao ler dados do sensor:', error);
      return null;
    }
  }, [sensorCharacteristic, connectToService]);

  const startNotifications = useCallback(async (
    onDataReceived: (data: SensorReading) => void
  ): Promise<() => void> => {
    let characteristic = sensorCharacteristic;

    if (DEBUG_SENSOR) {
      console.log('🔔 Iniciando notificações de sensores...');
      console.log('Característica existente:', !!characteristic);
    }

    if (!characteristic) {
      try {
        characteristic = await connectToService();
      } catch (error) {
        console.error('❌ Erro ao conectar ao serviço:', error);
        throw error;
      }
    }

    try {
      await characteristic.startNotifications();
      if (DEBUG_SENSOR) console.log('✅ Notificações iniciadas com sucesso');

      const handleNotification = (event: any) => {
        try {
          const dataView = event.target.value;
          if (!dataView) {
            console.warn('⚠️ Notificação recebida sem dados');
            return;
          }

          const data = new Uint8Array(dataView.buffer);
          if (DEBUG_SENSOR) {
            console.log('📡 Dados brutos recebidos:', data);
            console.log('📝 String recebida:', new TextDecoder('utf-8').decode(data));
          }

          const sensorData = parseSensorData(data);
          if (DEBUG_SENSOR) console.log('📊 Dados parseados:', sensorData);

          if (sensorData) {
            onDataReceived(sensorData);
          }
        } catch (err) {
          console.error('❌ Erro ao processar notificação:', err);
        }
      };

      characteristic.addEventListener('characteristicvaluechanged', handleNotification);

      return () => {
        if (DEBUG_SENSOR) console.log('🛑 Removendo listener de notificações');
        characteristic.removeEventListener('characteristicvaluechanged', handleNotification);
        characteristic.stopNotifications().catch(console.error);
      };
    } catch (error) {
      console.error('❌ Erro ao iniciar notificações:', error);
      throw error;
    }
  }, [sensorCharacteristic, connectToService]);

  return {
    readSensorData,
    startNotifications,
    isReady: !!sensorCharacteristic || !!gattServer?.connected,
  };
}

function parseSensorData(data: Uint8Array): SensorReading | null {
  try {
    // Converter Uint8Array para string
    const decoder = new TextDecoder('utf-8');
    const text = decoder.decode(data);
    
    console.log('Texto recebido do Arduino:', text);
    
    // O Arduino envia os valores separados por espaço: "123 456 789 012 345 "
    const values = text.trim().split(' ').filter(v => v.length > 0).map(Number);
    
    console.log('Valores parseados:', values);
    
    if (values.length < 5) {
      console.warn('Dados insuficientes recebidos. Esperado: 5, Recebido:', values.length, values);
      return null;
    }

    const reading = {
      thumb: values[0] || 0,
      index: values[1] || 0,
      middle: values[2] || 0,
      ring: values[3] || 0,
      pinky: values[4] || 0,
      palm: 0, // Arduino não tem sensor de palma
    };
    
    console.log('SensorReading final:', reading);
    return reading;
  } catch (error) {
    console.error('Erro ao parsear dados do sensor:', error);
    return null;
  }
}

