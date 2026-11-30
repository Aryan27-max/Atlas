import { describe, expect, it } from 'vitest'
import { EXIT_LOCKED, lockedMessage } from './engine'

// The engine exits with EXIT_LOCKED when another engine holds its data folder
// (engine/lock.py); the app shows the engine's own words instead of restarting.
describe('lockedMessage', () => {
  it('uses the message the engine printed', () => {
    const stderr =
      'some warning\nAtlas engine: Another copy of Atlas is already open on this computer. Quit it, then open Atlas again.\n'
    expect(lockedMessage(stderr)).toBe(
      'Another copy of Atlas is already open on this computer. Quit it, then open Atlas again.',
    )
  })

  it('falls back to the same wording when stderr was lost', () => {
    expect(lockedMessage('')).toBe(
      'Another copy of Atlas is already open on this computer. Quit it, then open Atlas again.',
    )
  })

  it('matches the engine exit code', () => {
    expect(EXIT_LOCKED).toBe(3)
  })
})
