export const isValidJSON = (str: string): boolean => {
  try {
    JSON.parse(str);
    return true;
  } catch {
    return false;
  }
};

export const safeJSONParse = <T>(str: string | T, defaultValue: T): T => {
  if (typeof str !== 'string') return str;
  try {
    return JSON.parse(str) as T;
  } catch {
    return defaultValue;
  }
};
