'use client';

import { useCallback, useEffect } from 'react';
import { useAtom, useSetAtom } from 'jotai';
import { deviceConnectionAtom, deviceRefAtom, gattServerAtom, disconnectHandlerRefAtom } from '@/store/deviceConnection';

export function useDeviceConnection() {
  const [connectionState, setConnectionState] = useAtom(deviceConnectionAtom);
  const [deviceRef, setDeviceRef] = useAtom(deviceRefAtom);
  const [gattServer, setGattServer] = useAtom(gattServerAtom);
  const [disconnectHandlerRef, setDisconnectHandlerRef] = useAtom(disconnectHandlerRefAtom);

  useEffect(() => {
    return () => {
      if (deviceRef?.gatt?.connected && disconnectHandlerRef) {
        deviceRef.removeEventListener('gattserverdisconnected', disconnectHandlerRef);
        deviceRef.gatt.disconnect();
      }
    };
  }, [deviceRef, disconnectHandlerRef]);

  const checkBluetoothSupport = useCallback(() => {
    return typeof window !== 'undefined' && 'bluetooth' in navigator;
  }, []);

  const connect = useCallback(async () => {
    if (!checkBluetoothSupport()) {
      setConnectionState((prev) => ({ ...prev, error: 'Bluetooth não é suportado neste navegador.' }));
      return;
    }

    setConnectionState((prev) => ({ ...prev, isConnecting: true, error: null }));

    try {
      console.log('🔍 Iniciando busca por dispositivo LUVA1...');
      const bluetooth = (navigator as any).bluetooth;
      const device = await bluetooth.requestDevice({
        filters: [
          { name: 'LUVA1' },
        ],
        optionalServices: ['19b10000-e8f0-537e-4f6c-d104768a1211'],
      });

      console.log('📱 Dispositivo encontrado:', device.name);

      if (!device.gatt) {
        throw new Error('Dispositivo não possui GATT server.');
      }

      const server = await device.gatt.connect();
      console.log('✅ Conectado ao servidor GATT');

      // Obter o serviço BLE
      const service = await server.getPrimaryService('19b10000-e8f0-537e-4f6c-d104768a1211');
      console.log('✅ Serviço BLE encontrado');

      // Obter a característica do LED
      const ledCharacteristic = await service.getCharacteristic('19b10002-e8f0-537e-4f6c-d104768a1211');
      console.log('✅ Característica LED encontrada');

      // Acender LED branco (standby) - ISSO FAZ O LED ACENDER!
      await ledCharacteristic.writeValue(new Uint8Array([0]));
      console.log('✅ LED acionado (branco/standby)');

      const handleDisconnect = () => {
        setConnectionState({
          isConnecting: false,
          isConnected: false,
          connectedDevice: null,
          error: null,
        });
        setDeviceRef(null);
        setGattServer(null);
        setDisconnectHandlerRef(null);
      };

      if (deviceRef && disconnectHandlerRef) {
        deviceRef.removeEventListener('gattserverdisconnected', disconnectHandlerRef);
      }

      device.addEventListener('gattserverdisconnected', handleDisconnect);
      setDeviceRef(device);
      setDisconnectHandlerRef(handleDisconnect);

      setConnectionState({
        isConnecting: false,
        isConnected: true,
        connectedDevice: {
          id: device.id,
          name: device.name || 'Dispositivo Desconhecido',
        },
        error: null,
      });
      
      // Salvar o server no store DEPOIS de tudo configurado
      setGattServer(server);
      console.log('💾 GATT Server salvo no store:', !!server, 'conectado:', server?.connected);
      console.log('🎉 Conexão completa estabelecida!');
    } catch (err: any) {
      console.error('❌ Erro ao conectar:', err);
      setConnectionState((prev) => ({ ...prev, isConnecting: false }));
      
      if (err.name === 'NotFoundError' || err.name === 'AbortError') {
        console.log('ℹ️ Conexão cancelada pelo usuário');
        setConnectionState((prev) => ({ ...prev, error: null }));
      } else if (err.name === 'SecurityError') {
        console.error('🔒 Erro de permissão');
        setConnectionState((prev) => ({ ...prev, error: 'Permissão negada. Permita o acesso ao Bluetooth.' }));
      } else {
        console.error('⚠️ Erro desconhecido:', err.message);
        setConnectionState((prev) => ({ ...prev, error: err.message || 'Erro ao conectar ao dispositivo.' }));
      }
    }
  }, [checkBluetoothSupport, deviceRef, disconnectHandlerRef, setConnectionState, setDeviceRef, setDisconnectHandlerRef]);

  const disconnect = useCallback(async () => {
    try {
      if (deviceRef?.gatt?.connected) {
        if (disconnectHandlerRef) {
          deviceRef.removeEventListener('gattserverdisconnected', disconnectHandlerRef);
        }
        deviceRef.gatt.disconnect();
      }
    } catch (err) {
      console.error('Erro ao desconectar:', err);
    } finally {
      setDeviceRef(null);
      setGattServer(null);
      setDisconnectHandlerRef(null);
      setConnectionState({
        isConnecting: false,
        isConnected: false,
        connectedDevice: null,
        error: null,
      });
    }
  }, [deviceRef, disconnectHandlerRef, setConnectionState, setDeviceRef, setGattServer, setDisconnectHandlerRef]);

  console.log('🔌 useDeviceConnection retornando:', {
    isConnected: connectionState.isConnected,
    gattServer: !!gattServer,
    gattServerConnected: gattServer?.connected
  });

  return {
    isConnecting: connectionState.isConnecting,
    isConnected: connectionState.isConnected,
    connectedDevice: connectionState.connectedDevice,
    error: connectionState.error,
    gattServer,
    connect,
    disconnect,
    checkBluetoothSupport,
  };
}
