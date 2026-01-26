import React, { useState } from 'react';
import {
  View,
  Text,
  StyleSheet,
  TextInput,
  TouchableOpacity,
  ScrollView,
  Alert,
} from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

const THEME_COLOR = '#255E67';
const ACCENT_COLOR = '#2FA678';
const TEXT_COLOR = '#133D2E';
const LIGHT_BG = '#FAFFFB';
const BORDER_COLOR = '#E3EFEA';

const RELATIONS = [
  'Father',
  'Mother',
  'Spouse',
  'Brother',
  'Sister',
  'Son',
  'Daughter',
  'Guardian',
];

interface AddFamilyProps {
  onBack: () => void;
}

const AddFamily = ({ onBack }: AddFamilyProps) => {
  const [contact, setContact] = useState('');
  const [relation, setRelation] = useState('');
  const [loading, setLoading] = useState(false);

  // --- LOGIC: WHO IS SENDING THE INVITE? ---
  // In a full app, this comes from your Login state. 
  // For your demo, we use '1' (Isha's ID).
  const loggedInUserId = 1; 

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  const isEmail = emailRegex.test(contact.trim());
  const canSubmit = isEmail && relation.length > 0;

  const handleSendInvite = async () => {
    if (!canSubmit) {
      Alert.alert('Invalid Input', 'Please enter a valid email and select relation');
      return;
    }

    setLoading(true);

    try {
      // Connects to your Python FastAPI backend
      const response = await fetch(
        `http://10.0.2.2:8000/users/family/invite?sender_id=${loggedInUserId}&receiver_email=${contact.trim()}&role_for_receiver=${relation}`,
        {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
        }
      );

      const result = await response.json();

      if (response.ok) {
        Alert.alert(
          'Invitation Sent!',
          `We found ${contact.trim()}. They will see your request in their notifications.`,
          [{ text: 'OK', onPress: () => onBack() }]
        );
      } else {
        // Handle "User Not Found" or "Family Full" errors from Backend
        Alert.alert('Invite Failed', result.detail || 'Something went wrong');
      }
    } catch (error) {
      Alert.alert(
        'Connection Error',
        'Could not reach the server. Make sure your Python backend is running!'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <SafeAreaView style={styles.safeArea}>
      <View style={styles.header}>
        <TouchableOpacity style={styles.backButton} onPress={onBack}>
          <Text style={styles.backIcon}>←</Text>
        </TouchableOpacity>
        <Text style={styles.headerTitle}>Add Family Member</Text>
        <View style={{ width: 32 }} />
      </View>

      <ScrollView contentContainerStyle={styles.container}>
        <Text style={styles.subtitle}>
          Invite your family using their Gmail account
        </Text>

        <View style={styles.inputGroup}>
          <Text style={styles.label}>Family member email</Text>
          <TextInput
            placeholder="example@gmail.com"
            value={contact}
            onChangeText={setContact}
            keyboardType="email-address"
            autoCapitalize="none"
            autoCorrect={false}
            style={styles.input}
          />
          <Text style={styles.helper}>
            Invitation will be sent securely to this email.
          </Text>
        </View>

        <View style={styles.inputGroup}>
          <Text style={styles.label}>Relation</Text>
          <View style={styles.relationGrid}>
            {RELATIONS.map(item => (
              <TouchableOpacity
                key={item}
                style={[
                  styles.relationChip,
                  relation === item && styles.relationChipActive,
                ]}
                onPress={() => setRelation(item)}
              >
                <Text
                  style={[
                    styles.relationText,
                    relation === item && styles.relationTextActive,
                  ]}
                >
                  {item}
                </Text>
              </TouchableOpacity>
            ))}
          </View>
        </View>

        <TouchableOpacity
          style={[styles.submitButton, !canSubmit && { opacity: 0.5 }]}
          disabled={!canSubmit || loading}
          onPress={handleSendInvite}
        >
          <Text style={styles.submitText}>
            {loading ? 'Processing...' : 'Send Invitation'}
          </Text>
        </TouchableOpacity>

        <View style={styles.infoBox}>
          <Text style={styles.infoText}>
            🔒 Family members must accept the in-app notification before appearing
            on your dashboard.
          </Text>
        </View>
      </ScrollView>
    </SafeAreaView>
  );
};

export default AddFamily;

const styles = StyleSheet.create({
  safeArea: { flex: 1, backgroundColor: LIGHT_BG },
  header: {
    flexDirection: 'row',
    alignItems: 'center',
    paddingHorizontal: 16,
    paddingVertical: 12,
    backgroundColor: '#FFFFFF',
    borderBottomWidth: 1,
    borderBottomColor: BORDER_COLOR,
    elevation: 4,
  },
  backButton: {
    width: 32,
    height: 32,
    borderRadius: 16,
    backgroundColor: LIGHT_BG,
    justifyContent: 'center',
    alignItems: 'center',
  },
  backIcon: { fontSize: 18, color: TEXT_COLOR, fontWeight: '800' },
  headerTitle: {
    flex: 1,
    fontSize: 18,
    fontWeight: '900',
    color: TEXT_COLOR,
    textAlign: 'center',
  },
  container: { padding: 20 },
  subtitle: { fontSize: 14, color: ACCENT_COLOR, marginBottom: 20, fontWeight: '600' },
  inputGroup: { marginBottom: 22 },
  label: { fontSize: 14, fontWeight: '800', color: TEXT_COLOR, marginBottom: 6 },
  input: {
    height: 52,
    borderWidth: 1,
    borderColor: BORDER_COLOR,
    borderRadius: 12,
    paddingHorizontal: 14,
    backgroundColor: '#fff',
    fontSize: 15,
  },
  helper: { fontSize: 11, color: '#7FAFA1', marginTop: 6, fontWeight: '600' },
  relationGrid: { flexDirection: 'row', flexWrap: 'wrap', gap: 10 },
  relationChip: {
    paddingVertical: 10,
    paddingHorizontal: 14,
    borderRadius: 20,
    borderWidth: 1,
    borderColor: BORDER_COLOR,
    backgroundColor: '#fff',
  },
  relationChipActive: { backgroundColor: THEME_COLOR, borderColor: THEME_COLOR },
  relationText: { fontSize: 13, fontWeight: '700', color: TEXT_COLOR },
  relationTextActive: { color: '#fff' },
  submitButton: {
    backgroundColor: THEME_COLOR,
    paddingVertical: 16,
    borderRadius: 14,
    alignItems: 'center',
    marginTop: 10,
    elevation: 8,
  },
  submitText: { color: '#fff', fontSize: 16, fontWeight: '900' },
  infoBox: { marginTop: 20, backgroundColor: '#EAF8F0', padding: 14, borderRadius: 12 },
  infoText: { fontSize: 12, color: TEXT_COLOR, fontWeight: '700', lineHeight: 18 },
});