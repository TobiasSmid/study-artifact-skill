export interface LogoProps { markOnly?: boolean; height?: number; label?: string }
export interface FrameProps { title?: string; tabs?: any; data?: any; footer?: any; level?: 2 | 3; className?: string; children?: any }
export interface TabsProps { items: { id?: string; label: string; count?: number }[]; value: string; label?: string; onChange?: (id: string) => void }
export interface DataProps { tone?: 'good' | 'bad' | 'warn' | 'muted' | 'ink'; ring?: boolean; mono?: boolean; muted?: boolean; children: any }
export interface MeterProps { value: number; total?: number; tone?: 'warn' | 'bad'; label?: string }
export interface ButtonProps { variant?: 'good' | 'neutral' | 'bad'; small?: boolean; type?: 'button' | 'submit'; disabled?: boolean; label?: string; onClick?: () => void; children: any }
export interface FieldProps { label: string; id?: string; type?: string; multiline?: boolean; wide?: boolean; placeholder?: string; value?: string; defaultValue?: string; help?: string; error?: string; onChange?: (e: any) => void }
export interface NoticeProps { tone?: 'success' | 'warning' | 'error' | 'info'; title?: string; actions?: any; children?: any }
export interface SecureLinkProps { value: string; label?: string; minutesLeft?: number; totalMinutes?: number; expired?: boolean }
export interface IconProps { name: string; size?: number; label?: string; className?: string }
export interface MenuItem { label?: string; icon?: string; shortcut?: string; href?: string; tone?: 'bad'; selected?: boolean; disabled?: boolean; separator?: boolean; heading?: string; onSelect?: () => void }
export interface MenuProps { items: MenuItem[]; label?: string; icon?: string; large?: boolean; start?: boolean }
export interface DialogProps { open: boolean; title: string; onClose?: () => void; footer?: any; children?: any }
export interface ToastProps { tone?: 'good' | 'bad' | 'muted'; action?: any; onClose?: () => void; children: any }
export interface StatProps { label: string; value: any; unit?: string; note?: any }
export interface DisclosureProps { title: string; open?: boolean; children?: any }
export interface FactsProps { items: [string, any, boolean?][] }
export declare function iconSvg(name: string, size?: number, label?: string): string;
export declare const icons: string[];
// Everything else is markup and classes, because most pages load no React: IconButton, Select, Check, Dot, Group, Rows, Table,
// Avatar, Chat, Tracker, Calendar and Nav. Each one's components/<Name>/README.md has the markup to write.
