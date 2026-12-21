export interface ApiResult<T> {
  code: number
  message: string
  data: T
}

/** 全组统一请求封装：后端接口都返回 ApiResult，这里统一拆包和抛错。 */
export async function request<T>(url: string, init?: RequestInit): Promise<T> {
  const response = await fetch(url, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  })
  const result = (await response.json()) as ApiResult<T>
  if (result.code !== 0) {
    throw new Error(result.message || '请求失败')
  }
  return result.data
}
