import { atom } from 'jotai';
import { atomWithStorage } from 'jotai/utils';

export interface BluetoothDevice {
  id: string;
  name: string;
}

export interface DeviceConnectionState {
  isConnecting: boolean;
  isConnected: boolean;
  connectedDevice: BluetoothDevice | null;
  error: string | null;
}

export const deviceConnectionAtom = atom<DeviceConnectionState>({
  isConnecting: false,
  isConnected: false,
  connectedDevice: null,
  error: null,
});

export const deviceRefAtom = atom<any>(null);
export const gattServerAtom = atom<any>(null);
export const disconnectHandlerRefAtom = atom<(() => void) | null>(null);

