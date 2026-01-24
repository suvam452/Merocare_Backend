import React, { useEffect, useRef, useState } from 'react';
import {
  View,
  Text,
  TouchableOpacity,
  StyleSheet,
  StatusBar,
  ScrollView,
  Alert,
  Dimensions,
  Animated,
  Easing,
  Pressable,
  Modal,
} from 'react-native';
import { SafeAreaView } from 'react-native-safe-area-context';

const { width, height } = Dimensions.get('window');

// THEME COLORS
const THEME_COLOR = '#255E67';
const TEXT_COLOR = '#133D2E';
const ACCENT_COLOR = '#2FA678';
const LIGHT_GRAY = '#F2F7F5';
const SOFT_BG = '#FAFFFB';

interface FamilyMember {
  id: number;
  full_name: string;
  family_role: string;
  is_main_member: boolean;
}

interface LandingProps {
  userName: string;
  onLogout: () => void;
  onOpenCheck: () => void;
  onOpenProfile: (mode: any) => void;
  onOpenAddFamily: () => void;
  onOpenNotification: () => void;
  onOpenHistory: (id: number) => void;
  onOpenReminders: () => void;
}

const Landing = ({
  userName,
  onLogout,
  onOpenCheck,
  onOpenProfile,
  onOpenAddFamily,
  onOpenNotification,
  onOpenHistory,
  onOpenReminders,
}: LandingProps) => {
  const [menuOpen, setMenuOpen] = useState(false);
  const [typewriterText, setTypewriterText] = useState('');
  const [typing, setTyping] = useState(false);
  const [photoModalVisible, setPhotoModalVisible] = useState(false);
  
  // NEW: State to show members list
  const [familyModalVisible, setFamilyModalVisible] = useState(false);

  const [localFamilyMembers, setLocalFamilyMembers] = useState<FamilyMember[]>([]);
  const [pendingInvites, setPendingInvites] = useState([]);
  const myId = 1; 
  const API_URL = 'http://10.0.2.2:8000';

  const fetchDashboardData = async () => {
    try {
      const listRes = await fetch(`${API_URL}/users/family/list/${myId}`);
      const listData = await listRes.json();
      setLocalFamilyMembers(listData);

      const inviteRes = await fetch(`${API_URL}/users/family/pending-requests/${myId}`);
      const inviteData = await inviteRes.json();
      setPendingInvites(inviteData);
    } catch (error) {
      console.log("Sync Error:", error);
    }
  };

  useEffect(() => {
    fetchDashboardData();
    const interval = setInterval(fetchDashboardData, 10000);
    return () => clearInterval(interval);
  }, []);

  // Drawer Animation Logic
  const menuAnim = useRef(new Animated.Value(0)).current;
  const menuWidth = Math.min(360, Math.round(width * 0.82));
  useEffect(() => {
    Animated.timing(menuAnim, {
      toValue: menuOpen ? 1 : 0,
      duration: 280,
      useNativeDriver: true,
      easing: Easing.out(Easing.cubic),
    }).start();
  }, [menuOpen]);

  const translateX = menuAnim.interpolate({
    inputRange: [0, 1],
    outputRange: [-menuWidth - 10, 0],
  });

  return (
    <View style={styles.mainContainer}>
      <StatusBar barStyle="dark-content" backgroundColor={SOFT_BG} />

      <SafeAreaView style={styles.safeArea}>
        {/* HEADER */}
        <View style={styles.headerContainer}>
          <View style={styles.headerLeft}>
            <TouchableOpacity onPress={() => setMenuOpen(!menuOpen)}>
              <View style={styles.hamburgerWrap}>
                <Text style={styles.menuIcon}>☰</Text>
                <Text style={styles.menuLabel}>Menu</Text>
              </View>
            </TouchableOpacity>
            <View style={styles.headerText}>
              <Text style={styles.greetingText}>Hi {userName.split(' ')[0]}!</Text>
              <Text style={styles.subText}>How are you feeling today?</Text>
            </View>
          </View>
          <View style={styles.headerRight}>
            <TouchableOpacity style={styles.iconButton} onPress={onOpenNotification}>
              <Text style={styles.iconText}>🔔</Text>
              {pendingInvites.length > 0 && <View style={styles.notificationBadge} />}
            </TouchableOpacity>
          </View>
        </View>

        <ScrollView contentContainerStyle={styles.scrollContent} showsVerticalScrollIndicator={false}>
          {/* SYMPTOM CARD */}
          <View style={styles.symptomCard}>
            <View style={styles.symptomTopRow}>
              <View style={styles.emojiCircle}><Text style={styles.emojiBig}>🩺</Text></View>
              <View style={styles.symptomRightText}>
                <Text style={styles.symptomTitle}>Check symptoms</Text>
                <Text style={styles.symptomSubtitle}>Just Click To Enjoy Service</Text>
              </View>
            </View>
            <TouchableOpacity style={styles.startBtn} onPress={onOpenCheck}>
               <Text style={styles.startBtnText}>Start Check</Text>
            </TouchableOpacity>
          </View>

          {/* SERVICES */}
          <View style={styles.servicesGrid}>
            <TouchableOpacity style={styles.serviceCard} onPress={() => onOpenHistory(myId)}>
               <View style={[styles.sIcon, {backgroundColor: '#E3F2FD'}]}><Text>🧾</Text></View>
               <Text style={styles.sLabel}>History</Text>
            </TouchableOpacity>
            <TouchableOpacity style={styles.serviceCard} onPress={onOpenAddFamily}>
               <View style={[styles.sIcon, {backgroundColor: '#E8F5E9'}]}><Text>👨‍👩‍👧</Text></View>
               <Text style={styles.sLabel}>Add Family</Text>
            </TouchableOpacity>
            <TouchableOpacity style={styles.serviceCard} onPress={onOpenReminders}>
               <View style={[styles.sIcon, {backgroundColor: '#FFF3E0'}]}><Text>⏰</Text></View>
               <Text style={styles.sLabel}>Reminders</Text>
            </TouchableOpacity>
          </View>

          {/* FAMILY NETWORK SECTION */}
          <View style={styles.familySection}>
            <Text style={styles.sectionTitle}>Family Network</Text>

            {localFamilyMembers.length === 0 ? (
              <View style={styles.emptyCard}>
                <Text style={styles.emptyText}>No family members linked yet.</Text>
              </View>
            ) : (
              <TouchableOpacity 
                style={styles.groupCard} 
                onPress={() => setFamilyModalVisible(true)}
                activeOpacity={0.7}
              >
                <View style={styles.groupIconBox}>
                  <Text style={{fontSize: 22}}>👨‍👩‍👧‍👦</Text>
                </View>
                <View style={{flex: 1}}>
                  <Text style={styles.groupName}>{userName.split(' ')[0]}'s Family Group</Text>
                  <Text style={styles.groupCount}>{localFamilyMembers.length} Members Linked</Text>
                </View>
                <Text style={styles.arrow}>›</Text>
              </TouchableOpacity>
            )}
          </View>
        </ScrollView>

        {/* --- MODAL TO VIEW MEMBERS --- */}
        <Modal
          visible={familyModalVisible}
          animationType="slide"
          transparent={true}
          onRequestClose={() => setFamilyModalVisible(false)}
        >
          <View style={styles.modalOverlay}>
            <View style={styles.familyHubContainer}>
              <View style={styles.hubHeader}>
                <Text style={styles.hubTitle}>Family Members</Text>
                <TouchableOpacity onPress={() => setFamilyModalVisible(false)} style={styles.closeHub}>
                  <Text style={styles.closeHubText}>✕</Text>
                </TouchableOpacity>
              </View>

              <ScrollView style={{padding: 20}}>
                {localFamilyMembers.map((member) => (
                  <TouchableOpacity 
                    key={member.id} 
                    style={styles.memberRow}
                    onPress={() => {
                      setFamilyModalVisible(false);
                      onOpenHistory(member.id);
                    }}
                  >
                    <View style={styles.memberAvatar}>
                      <Text style={styles.avatarChar}>{member.full_name?.[0]}</Text>
                    </View>
                    <View style={{flex: 1}}>
                      <Text style={styles.memberName}>{member.full_name}</Text>
                      <Text style={styles.memberRole}>{member.family_role?.toUpperCase() || 'MEMBER'}</Text>
                    </View>
                    <Text style={styles.viewHistoryTxt}>History ›</Text>
                  </TouchableOpacity>
                ))}
              </ScrollView>
              
              <TouchableOpacity style={styles.addMoreBtn} onPress={() => { setFamilyModalVisible(false); onOpenAddFamily(); }}>
                 <Text style={styles.addMoreBtnText}>+ Add New Member</Text>
              </TouchableOpacity>
            </View>
          </View>
        </Modal>

        {/* --- DRAWER (Original) --- */}
        <Animated.View pointerEvents={menuOpen ? 'auto' : 'none'} style={[styles.overlay, { opacity: menuAnim }]}>
           <Pressable style={{flex:1}} onPress={() => setMenuOpen(false)} />
        </Animated.View>
        <Animated.View style={[styles.drawer, { width: menuWidth, transform: [{ translateX }] }]}>
            <View style={{padding: 20}}>
                <Text style={styles.profileName}>{userName}</Text>
                <View style={styles.divider} />
                <TouchableOpacity onPress={onLogout} style={styles.logoutBtn}>
                  <Text style={{color: '#FFF', fontWeight: 'bold'}}>Logout</Text>
                </TouchableOpacity>
            </View>
        </Animated.View>

      </SafeAreaView>
    </View>
  );
};

export default Landing;

const styles = StyleSheet.create({
  mainContainer: { flex: 1, backgroundColor: SOFT_BG },
  safeArea: { flex: 1 },
  headerContainer: { flexDirection: 'row', alignItems: 'center', justifyContent: 'space-between', paddingHorizontal: 20, paddingVertical: 15 },
  headerLeft: { flexDirection: 'row', alignItems: 'center' },
  hamburgerWrap: { padding: 10, backgroundColor: '#EAF8F0', borderRadius: 12, flexDirection: 'row', alignItems: 'center' },
  menuIcon: { color: THEME_COLOR, fontWeight: 'bold', marginRight: 5 },
  menuLabel: { color: THEME_COLOR, fontWeight: 'bold', fontSize: 12 },
  headerText: { marginLeft: 12 },
  greetingText: { fontSize: 18, fontWeight: '900', color: TEXT_COLOR },
  subText: { fontSize: 12, color: ACCENT_COLOR },
  headerRight: { flexDirection: 'row' },
  iconButton: { width: 45, height: 45, borderRadius: 12, backgroundColor: '#FFF', justifyContent: 'center', alignItems: 'center', elevation: 2 },
  notificationBadge: { position: 'absolute', top: 10, right: 10, width: 8, height: 8, borderRadius: 4, backgroundColor: 'red' },
  scrollContent: { padding: 20 },
  
  symptomCard: { backgroundColor: THEME_COLOR, borderRadius: 20, padding: 20, marginBottom: 25 },
  symptomTopRow: { flexDirection: 'row', alignItems: 'center', marginBottom: 15 },
  emojiCircle: { width: 50, height: 50, backgroundColor: '#FFF', borderRadius: 12, justifyContent: 'center', alignItems: 'center', marginRight: 15 },
  emojiBig: { fontSize: 24 },
  symptomTitle: { color: '#FFF', fontSize: 18, fontWeight: 'bold' },
  symptomSubtitle: { color: '#B2DFDB', fontSize: 12 },
  startBtn: { backgroundColor: '#FFF', paddingVertical: 12, borderRadius: 12, alignItems: 'center' },
  startBtnText: { color: THEME_COLOR, fontWeight: '900' },

  servicesGrid: { flexDirection: 'row', justifyContent: 'space-between', marginBottom: 25 },
  serviceCard: { width: '31%', backgroundColor: '#FFF', padding: 15, borderRadius: 18, alignItems: 'center', elevation: 3 },
  sIcon: { width: 45, height: 45, borderRadius: 12, justifyContent: 'center', alignItems: 'center', marginBottom: 8 },
  sLabel: { fontSize: 11, fontWeight: 'bold', color: TEXT_COLOR },

  familySection: { marginBottom: 20 },
  sectionTitle: { fontSize: 16, fontWeight: 'bold', color: TEXT_COLOR, marginBottom: 12 },
  groupCard: { backgroundColor: '#FFF', borderRadius: 20, padding: 18, flexDirection: 'row', alignItems: 'center', elevation: 5 },
  groupIconBox: { width: 50, height: 50, borderRadius: 15, backgroundColor: LIGHT_GRAY, justifyContent: 'center', alignItems: 'center', marginRight: 15 },
  groupName: { fontSize: 15, fontWeight: '800', color: TEXT_COLOR },
  groupCount: { fontSize: 12, color: ACCENT_COLOR, fontWeight: '600' },
  arrow: { fontSize: 24, color: '#CCC' },

  // MODAL STYLES
  modalOverlay: { flex: 1, backgroundColor: 'rgba(0,0,0,0.6)', justifyContent: 'flex-end' },
  familyHubContainer: { backgroundColor: '#FFF', borderTopLeftRadius: 30, borderTopRightRadius: 30, height: height * 0.7 },
  hubHeader: { flexDirection: 'row', justifyContent: 'space-between', padding: 25, borderBottomWidth: 1, borderBottomColor: '#EEE' },
  hubTitle: { fontSize: 20, fontWeight: '900', color: TEXT_COLOR },
  closeHub: { backgroundColor: '#F5F5F5', width: 35, height: 35, borderRadius: 10, justifyContent: 'center', alignItems: 'center' },
  memberRow: { flexDirection: 'row', alignItems: 'center', marginBottom: 20, backgroundColor: '#FAFAFA', padding: 12, borderRadius: 15 },
  memberAvatar: { width: 45, height: 45, borderRadius: 12, backgroundColor: THEME_COLOR, justifyContent: 'center', alignItems: 'center', marginRight: 12 },
  avatarChar: { color: '#FFF', fontWeight: 'bold', fontSize: 18 },
  memberName: { fontSize: 15, fontWeight: 'bold', color: TEXT_COLOR },
  memberRole: { fontSize: 10, color: ACCENT_COLOR, fontWeight: 'bold' },
  viewHistoryTxt: { fontSize: 12, color: THEME_COLOR, fontWeight: 'bold' },
  addMoreBtn: { margin: 25, backgroundColor: THEME_COLOR, padding: 15, borderRadius: 15, alignItems: 'center' },
  addMoreBtnText: { color: '#FFF', fontWeight: 'bold' },

  // DRAWER
  overlay: { ...StyleSheet.absoluteFillObject, backgroundColor: '#000', zIndex: 10 },
  drawer: { position: 'absolute', left: 0, top: 0, bottom: 0, backgroundColor: '#FFF', zIndex: 11 },
  profileName: { fontSize: 18, fontWeight: 'bold', marginTop: 40 },
  divider: { height: 1, backgroundColor: '#EEE', marginVertical: 20 },
  logoutBtn: { backgroundColor: '#FF5252', padding: 15, borderRadius: 10, alignItems: 'center' }
});